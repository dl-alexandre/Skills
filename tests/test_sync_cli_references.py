from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "sync_cli_references.py"
FIXTURE = ROOT / "tests" / "fixtures" / "tool-schema.json"
SPEC = importlib.util.spec_from_file_location("sync_cli_references", SCRIPT)
sync = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(sync)


def make_fixture_skills(directory: Path) -> Path:
    skills_root = directory / "skills-repo"
    for tool, skill_dir in sync.TOOLS.items():
        skill_path = skills_root / "skills" / skill_dir / "SKILL.md"
        skill_path.parent.mkdir(parents=True, exist_ok=True)
        skill_path.write_text(
            "---\nname: fixture\ndescription: fixture\n---\n\n"
            f"```bash\n{tool} --version\n{tool} schema\n"
            f"{tool} doctor\n{tool} auth status\n"
            f"{tool} completion bash\n{tool} check-update\n```\n\n"
            "## Generated command reference\n\n"
            f"{sync.BEGIN_MARKER}\n{sync.END_MARKER}\n",
            encoding="utf-8",
        )
    unrelated = skills_root / "skills" / "monorepo-cli" / "SKILL.md"
    unrelated.parent.mkdir(parents=True)
    unrelated.write_text("---\nname: monorepo-cli\ndescription: other skill\n---\n")
    return skills_root


def make_fixture_binaries(directory: Path, log_path: Path) -> Path:
    bin_dir = directory / "bin"
    bin_dir.mkdir()
    fixture_path = FIXTURE.resolve()
    for tool in sync.TOOLS:
        binary = bin_dir / tool
        binary.write_text(
            "#!/usr/bin/env python3\n"
            "import json, os, pathlib, sys\n"
            "args = sys.argv[1:]\n"
            "with open(os.environ['SCHEMA_CALL_LOG'], 'a', encoding='utf-8') as log:\n"
            "    log.write(pathlib.Path(sys.argv[0]).name + ' ' + ' '.join(args) + '\\n')\n"
            "if args != ['schema']:\n"
            "    raise SystemExit('fixture only supports schema')\n"
            f"schema = json.loads(pathlib.Path({str(fixture_path)!r}).read_text())\n"
            "schema['name'] = pathlib.Path(sys.argv[0]).name\n"
            "print(json.dumps(schema))\n",
            encoding="utf-8",
        )
        binary.chmod(0o755)
    return bin_dir


class SchemaReferenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.schema = sync.validate_schema("ups", self.fixture)

    def test_generated_reference_uses_paths_and_flag_names_from_schema(self) -> None:
        rendered = sync.render_reference("ups", self.schema)
        self.assertIn("`track` — Track a package.", rendered)
        self.assertIn("Arguments: `id` (string)", rendered)
        self.assertIn("Flags: `--raw` (bool)", rendered)
        self.assertIn("Global flags: `--format` (string)", rendered)
        self.assertNotIn("ups track", rendered)

    def test_handwritten_command_examples_are_checked_without_running_them(self) -> None:
        sync.validate_invocation(
            "ups", ["track", "1Z123", "--raw"], self.schema, "fixture:1"
        )
        sync.validate_invocation(
            "ups", ["--format", "json", "track", "1Z123"], self.schema, "fixture:1"
        )
        with self.assertRaisesRegex(sync.ReferenceError, "positional argument"):
            sync.validate_invocation("ups", ["track"], self.schema, "fixture:1")
        with self.assertRaisesRegex(sync.ReferenceError, "unknown ups flag"):
            sync.validate_invocation(
                "ups", ["track", "1Z123", "--imaginary"], self.schema, "fixture:2"
            )
        with self.assertRaisesRegex(sync.ReferenceError, "unknown ups command"):
            sync.validate_invocation("ups", ["invented"], self.schema, "fixture:3")

    def test_flag_schema_names_must_not_include_cli_prefix(self) -> None:
        invalid = json.loads(json.dumps(self.fixture))
        invalid["commands"][0]["flags"][0]["name"] = "--raw"
        with self.assertRaisesRegex(sync.ReferenceError, "leading dashes"):
            sync.validate_schema("ups", invalid)

    def test_bin_dir_generator_only_invokes_schema_and_check_is_read_only(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            temp_path = Path(temp)
            skills_root = make_fixture_skills(temp_path)
            log_path = temp_path / "schema-calls.txt"
            bin_dir = make_fixture_binaries(temp_path, log_path)
            environment = {**os.environ, "SCHEMA_CALL_LOG": str(log_path)}

            generated = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--bin-dir",
                    str(bin_dir),
                    "--skills-dir",
                    str(skills_root),
                ],
                check=False,
                capture_output=True,
                text=True,
                env=environment,
            )
            self.assertEqual(generated.returncode, 0, generated.stderr)
            self.assertIn("synchronized for 13 tools", generated.stdout)
            for tool, skill_dir in sync.TOOLS.items():
                reference = (
                    skills_root / "skills" / skill_dir / "SKILL.md"
                ).read_text(encoding="utf-8")
                self.assertIn("`track` — Track a package.", reference)

            before_check = {
                path: path.read_text(encoding="utf-8")
                for path in (skills_root / "skills").rglob("SKILL.md")
            }
            checked = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--bin-dir",
                    str(bin_dir),
                    "--skills-dir",
                    str(skills_root),
                    "--check",
                ],
                check=False,
                capture_output=True,
                text=True,
                env=environment,
            )
            self.assertEqual(checked.returncode, 0, checked.stderr)
            after_check = {
                path: path.read_text(encoding="utf-8")
                for path in (skills_root / "skills").rglob("SKILL.md")
            }
            self.assertEqual(before_check, after_check)
            calls = log_path.read_text(encoding="utf-8").splitlines()
            expected = [f"{tool} schema" for tool in sync.TOOLS]
            self.assertEqual(calls, expected + expected)

    def test_unknown_handwritten_example_reports_file_and_line(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            skills_root = Path(temp)
            skill_file = skills_root / "skills" / "ups-cli" / "SKILL.md"
            skill_file.parent.mkdir(parents=True)
            skill_file.write_text(
                f"{sync.BEGIN_MARKER}\n{sync.END_MARKER}\n"
                "```bash\nups invented\n```\n",
                encoding="utf-8",
            )
            errors = sync.validate_examples(skills_root, {"ups": self.schema})
            self.assertEqual(len(errors), 1)
            self.assertIn("SKILL.md:4", errors[0])
            self.assertIn("unknown ups command", errors[0])


    def test_skill_docs_keep_application_commands_in_generated_sections(self) -> None:
        schemas = {
            tool: sync.validate_schema(tool, {"name": tool, "commands": [], "flags": []})
            for tool in sync.TOOLS
        }
        self.assertEqual(sync.validate_examples(ROOT, schemas), [])


if __name__ == "__main__":
    unittest.main()
