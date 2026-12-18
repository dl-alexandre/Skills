#!/usr/bin/env python3
"""Generate and check command references from each CLI's JSON schema.

Only the explicit ``<binary> schema`` invocation is run. Markdown examples are
tokenized and checked in-process; they are never executed.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterable


TOOLS = {
    "abc": "abc-cli",
    "aca": "aca-cli",
    "ams": "ams-cli",
    "ask": "ask-cli",
    "cimis": "cimis-cli",
    "gdrv": "gdrv-cli",
    "gpd": "gpd-cli",
    "grokipedia": "grokipedia-cli",
    "mpr": "mpr-cli",
    "ups": "ups-cli",
    "unifi": "unifi-cli",
    "usm": "usm-cli",
    "x": "x-cli",
}

BEGIN_MARKER = "<!-- BEGIN GENERATED CLI REFERENCE -->"
END_MARKER = "<!-- END GENERATED CLI REFERENCE -->"
BUILT_INS = {
    ("schema",),
    ("doctor",),
    ("auth", "status"),
    ("completion", "bash"),
    ("check-update",),
}
SHELL_SEPARATORS = {";", "&&", "||", "|", "&"}


class ReferenceError(ValueError):
    """Invalid schema, command example, or generated reference."""


def _named_items(
    value: Any, label: str, required_default: bool = False
) -> list[dict[str, Any]]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ReferenceError(f"{label} must be a JSON array")
    result: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in value:
        if not isinstance(item, dict):
            raise ReferenceError(f"each {label} entry must be an object")
        name = item.get("name")
        value_type = item.get("type")
        if not isinstance(name, str) or not name.strip():
            raise ReferenceError(f"each {label} entry needs a non-empty name")
        if name != name.strip():
            raise ReferenceError(f"{label} name {name!r} has surrounding whitespace")
        if any(character.isspace() for character in name):
            raise ReferenceError(f"{label} name {name!r} must be one word")
        if name.startswith("-"):
            raise ReferenceError(f"{label} name {name!r} must not include leading dashes")
        if name in seen:
            raise ReferenceError(f"duplicate {label} name {name!r}")
        if not isinstance(value_type, str) or not value_type.strip():
            raise ReferenceError(f"{label} {name!r} needs a non-empty type")
        if value_type != value_type.strip():
            raise ReferenceError(f"{label} {name!r} type has surrounding whitespace")
        required = item.get("required", required_default)
        if not isinstance(required, bool):
            raise ReferenceError(f"{label} {name!r} has a non-boolean required value")
        result.append({**item, "name": name, "type": value_type, "required": required})
        seen.add(name)
    return result


def validate_schema(expected_name: str, schema: Any) -> dict[str, Any]:
    if not isinstance(schema, dict):
        raise ReferenceError("schema root must be a JSON object")
    if schema.get("name") != expected_name:
        raise ReferenceError(
            f"schema name must be {expected_name!r}, got {schema.get('name')!r}"
        )
    commands = schema.get("commands")
    if not isinstance(commands, list):
        raise ReferenceError("schema commands must be a JSON array")

    normalized_commands: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    for command in commands:
        if not isinstance(command, dict):
            raise ReferenceError("each command must be a JSON object")
        path = command.get("path")
        if not isinstance(path, str) or not path.strip() or path != path.strip():
            raise ReferenceError("each command needs a non-empty, trimmed path")
        if any(character in path for character in "\r\n\t"):
            raise ReferenceError(f"command path {path!r} must be one flat line")
        path_parts = path.split()
        if path != " ".join(path_parts):
            raise ReferenceError(f"command path {path!r} must use single spaces")
        if not path_parts or any(part.startswith("-") for part in path_parts):
            raise ReferenceError(f"command path {path!r} must contain command words only")
        if path_parts[0] == expected_name or "/" in path:
            raise ReferenceError(
                f"command path {path!r} must omit the binary name and use plain words"
            )
        normalized_path = " ".join(path_parts)
        if normalized_path in seen_paths:
            raise ReferenceError(f"duplicate command path {normalized_path!r}")
        help_text = command.get("help")
        if not isinstance(help_text, str):
            raise ReferenceError(f"command {normalized_path!r} help must be a string")
        normalized_commands.append(
            {
                **command,
                "path": normalized_path,
                "help": help_text,
                "flags": _named_items(command.get("flags", []), "command flag"),
                "arguments": _named_items(
                    command.get("arguments", []),
                    "command argument",
                    required_default=True,
                ),
            }
        )
        seen_paths.add(normalized_path)

    return {
        **schema,
        "commands": normalized_commands,
        "flags": _named_items(schema.get("flags", []), "global flag"),
    }


def read_binary_schema(bin_dir: Path, tool: str) -> dict[str, Any]:
    binary = bin_dir / tool
    if not binary.is_file():
        raise ReferenceError(f"missing CLI binary: {binary}")
    if not os.access(binary, os.X_OK):
        raise ReferenceError(f"CLI binary is not executable: {binary}")
    try:
        result = subprocess.run(
            [str(binary), "schema"],
            check=False,
            capture_output=True,
            text=True,
            timeout=20,
            shell=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ReferenceError(f"could not read {tool} schema: {exc}") from exc
    if result.returncode != 0:
        detail = result.stderr.strip() or f"exit status {result.returncode}"
        raise ReferenceError(f"{tool} schema failed: {detail}")
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise ReferenceError(f"{tool} schema did not return valid JSON: {exc}") from exc
    try:
        return validate_schema(tool, payload)
    except ReferenceError as exc:
        raise ReferenceError(f"invalid {tool} schema: {exc}") from exc


def _markdown_code(text: str) -> str:
    return text.replace("\\", "\\\\").replace("`", "\\`").replace("|", "\\|")


def _schema_item(item: dict[str, Any], prefix: str) -> str:
    return f"`{prefix}{_markdown_code(item['name'])}` ({_markdown_code(item['type'])})"


def render_reference(tool: str, schema: dict[str, Any]) -> str:
    lines = [
        BEGIN_MARKER,
        f"_Generated from `{tool} schema`; command paths omit the binary name._",
    ]
    for command in schema["commands"]:
        help_text = " ".join(command["help"].split())
        suffix = f" — {_markdown_code(help_text)}" if help_text else ""
        lines.append(f"- `{_markdown_code(command['path'])}`{suffix}")
        if command["arguments"]:
            args = ", ".join(_schema_item(arg, "") for arg in command["arguments"])
            lines.append(f"  - Arguments: {args}")
        if command["flags"]:
            flags = ", ".join(_schema_item(flag, "--") for flag in command["flags"])
            lines.append(f"  - Flags: {flags}")
    if schema["flags"]:
        flags = ", ".join(_schema_item(flag, "--") for flag in schema["flags"])
        lines.append(f"- Global flags: {flags}")
    if not schema["commands"] and not schema["flags"]:
        lines.append("- No application commands or global flags are defined.")
    lines.append(END_MARKER)
    return "\n".join(lines)


def replace_reference(document: str, reference: str, path: Path) -> str:
    begin_count = document.count(BEGIN_MARKER)
    end_count = document.count(END_MARKER)
    if begin_count != 1 or end_count != 1:
        raise ReferenceError(
            f"{path}: expected exactly one generated-reference marker pair"
        )
    start = document.index(BEGIN_MARKER)
    end = document.index(END_MARKER)
    if end < start:
        raise ReferenceError(f"{path}: generated-reference markers are reversed")
    end += len(END_MARKER)
    return document[:start] + reference + document[end:]


def _without_generated_reference(document: str, path: Path) -> str:
    begin_count = document.count(BEGIN_MARKER)
    end_count = document.count(END_MARKER)
    if begin_count == 0 and end_count == 0:
        return document
    if begin_count != 1 or end_count != 1:
        raise ReferenceError(
            f"{path}: expected exactly one generated-reference marker pair"
        )
    start = document.index(BEGIN_MARKER)
    end = document.index(END_MARKER)
    if end < start:
        raise ReferenceError(f"{path}: generated-reference markers are reversed")
    end += len(END_MARKER)
    generated = document[start:end]
    blanked = "".join("\n" if character == "\n" else " " for character in generated)
    return document[:start] + blanked + document[end:]


def _tokenize_shell_line(line: str) -> list[list[str]]:
    """Split shell-like text for inspection without evaluating shell syntax."""
    lexer = shlex.shlex(line, posix=True, punctuation_chars=";&|")
    lexer.whitespace_split = True
    lexer.commenters = "#"
    segments: list[list[str]] = [[]]
    try:
        for token in lexer:
            if token in SHELL_SEPARATORS or (
                token and set(token) <= {";", "&", "|"}
            ):
                segments.append([])
            else:
                segments[-1].append(token)
    except ValueError:
        return []
    return segments


def _code_lines(document: str) -> Iterable[tuple[int, str]]:
    """Yield lines from fenced examples and standalone inline code spans."""
    fenced_ranges: list[tuple[int, int]] = []
    lines = document.splitlines()
    fence_start: int | None = None
    fence_body_start = 0
    fence_content: list[str] = []
    for index, line in enumerate(lines):
        if fence_start is None and line.startswith("```"):
            fence_start = index
            fence_body_start = index + 1
            fence_content = []
        elif fence_start is not None and line.startswith("```"):
            fenced_ranges.append((fence_start, index))
            for offset, fenced_line in enumerate(fence_content):
                yield fence_body_start + offset + 1, fenced_line
            fence_start = None
        elif fence_start is not None:
            fence_content.append(line)

    def in_fence(index: int) -> bool:
        return any(start <= index <= end for start, end in fenced_ranges)

    for index, line in enumerate(lines):
        if in_fence(index) or line.startswith("```"):
            continue
        for match in shlex_inline_matches(line):
            yield index + 1, match


def shlex_inline_matches(line: str) -> list[str]:
    """Return backtick spans that may contain a command example."""
    matches: list[str] = []
    start = 0
    while True:
        opening = line.find("`", start)
        if opening < 0:
            break
        closing = line.find("`", opening + 1)
        if closing < 0:
            break
        matches.append(line[opening + 1 : closing])
        start = closing + 1
    return matches


def _is_tool_invocation(
    tokens: list[str], tool_names: set[str]
) -> tuple[str, list[str]] | None:
    if len(tokens) < 2:
        return None
    executable = tokens[0]
    if executable.startswith("./") or "/" in executable:
        executable = Path(executable).name
    if executable not in tool_names:
        return None
    return executable, tokens[1:]


def validate_invocation(
    tool: str, args: list[str], schema: dict[str, Any], source: str
) -> None:
    if args == ["--version"]:
        return
    if tuple(args) in BUILT_INS:
        return

    # Root flags can precede the command path. Strip only schema-declared
    # globals here; command flags are checked after the route is resolved.
    root_flags = {flag["name"]: flag for flag in schema["flags"]}
    command_search: list[str] = []
    seen_flags: set[str] = set()
    index = 0
    while index < len(args):
        token = args[index]
        if token.startswith("--"):
            name, equals, _value = token[2:].partition("=")
            flag = root_flags.get(name)
            if flag is not None:
                seen_flags.add(name)
                is_boolean = flag["type"].lower() in {"bool", "boolean"}
                if equals:
                    if is_boolean:
                        raise ReferenceError(
                            f"{source}: boolean {tool} flag --{name} must not use =value"
                        )
                    index += 1
                    continue
                if not is_boolean:
                    if index + 1 >= len(args):
                        raise ReferenceError(
                            f"{source}: {tool} flag --{name} needs a value"
                        )
                    index += 2
                    continue
                index += 1
                continue
        command_search.append(token)
        index += 1

    commands = schema["commands"]
    matching = [
        command
        for command in commands
        if command_search[: len(command["path"].split())] == command["path"].split()
    ]
    if not matching:
        raise ReferenceError(
            f"{source}: unknown {tool} command path {' '.join(args)!r}"
        )
    command = max(matching, key=lambda entry: len(entry["path"].split()))
    command_words = command["path"].split()
    tail = command_search[len(command_words) :]
    flag_defs = {flag["name"]: flag for flag in [*schema["flags"], *command["flags"]]}
    positional_count = 0
    index = 0
    options_ended = False
    while index < len(tail):
        token = tail[index]
        if token == "--" and not options_ended:
            options_ended = True
            index += 1
            continue
        if not options_ended and token.startswith("--"):
            flag_token, equals, _value = token[2:].partition("=")
            flag = flag_defs.get(flag_token)
            if flag is None:
                raise ReferenceError(f"{source}: unknown {tool} flag {token!r}")
            seen_flags.add(flag_token)
            is_boolean = flag["type"].lower() in {"bool", "boolean"}
            if equals:
                if is_boolean:
                    raise ReferenceError(
                        f"{source}: boolean {tool} flag --{flag_token} must not use =value"
                    )
                index += 1
                continue
            if not is_boolean:
                if index + 1 >= len(tail):
                    raise ReferenceError(
                        f"{source}: {tool} flag --{flag_token} needs a value"
                    )
                index += 2
                continue
            index += 1
            continue
        positional_count += 1
        index += 1

    arguments = command["arguments"]
    required_positions = [
        position for position, argument in enumerate(arguments) if argument["required"]
    ]
    minimum_arguments = max(required_positions) + 1 if required_positions else 0
    if positional_count < minimum_arguments or positional_count > len(arguments):
        allowed = f"{minimum_arguments}..{len(arguments)}"
        raise ReferenceError(
            f"{source}: {tool} {command['path']} has {positional_count} positional "
            f"argument(s); schema allows {allowed}"
        )
    missing_flags = [
        flag["name"]
        for flag in flag_defs.values()
        if flag["required"] and flag["name"] not in seen_flags
    ]
    if missing_flags:
        names = ", ".join(f"--{name}" for name in missing_flags)
        raise ReferenceError(f"{source}: {tool} {command['path']} needs {names}")


def validate_examples(skills_root: Path, schemas: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    tool_names = set(schemas)
    skill_files = sorted((skills_root / "skills").rglob("SKILL.md"))
    for path in skill_files:
        try:
            text = _without_generated_reference(path.read_text(encoding="utf-8"), path)
        except (OSError, ReferenceError) as exc:
            errors.append(str(exc))
            continue
        for line_number, code_line in _code_lines(text):
            pending = ""
            pending_line = line_number
            for part in code_line.splitlines() or [code_line]:
                continued = part.rstrip().endswith("\\")
                piece = part.rstrip()[:-1] if continued else part
                pending = f"{pending} {piece}".strip()
                if continued:
                    continue
                for segment in _tokenize_shell_line(pending):
                    invocation = _is_tool_invocation(segment, tool_names)
                    if invocation is None:
                        continue
                    tool, args = invocation
                    try:
                        validate_invocation(
                            tool, args, schemas[tool], f"{path}:{pending_line}"
                        )
                    except ReferenceError as exc:
                        errors.append(str(exc))
                pending = ""
                pending_line = line_number
            if pending:
                errors.append(f"{path}:{pending_line}: unfinished shell continuation")
    return errors


def synchronize(bin_dir: Path, skills_root: Path, check: bool = False) -> list[str]:
    schemas = {tool: read_binary_schema(bin_dir, tool) for tool in TOOLS}
    errors = validate_examples(skills_root, schemas)
    if errors:
        return errors

    updates: list[tuple[Path, str, str]] = []
    for tool, skill_dir in TOOLS.items():
        path = skills_root / "skills" / skill_dir / "SKILL.md"
        try:
            original = path.read_text(encoding="utf-8")
            expected = render_reference(tool, schemas[tool])
            updated = replace_reference(original, expected, path)
        except (OSError, ReferenceError) as exc:
            errors.append(str(exc))
            continue
        updates.append((path, original, updated))

    if errors:
        return errors
    if check:
        for path, original, updated in updates:
            if updated != original:
                errors.append(f"{path}: generated CLI reference is missing or out of date")
        return errors

    for path, original, updated in updates:
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            print(f"updated {path}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bin-dir",
        required=True,
        type=Path,
        help="directory containing executable binaries named abc, aca, ams, ask, cimis, gdrv, gpd, grokipedia, mpr, ups, unifi, usm, and x",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Skills submodule root (defaults to this script's parent repository)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify generated references and command examples without writing files",
    )
    args = parser.parse_args(argv)
    errors = synchronize(args.bin_dir.resolve(), args.skills_dir.resolve(), check=args.check)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    action = "checked" if args.check else "synchronized"
    print(f"CLI references {action} for {len(TOOLS)} tools; command examples validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
