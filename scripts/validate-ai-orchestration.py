from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    ".github/agents/orchestrator.agent.md",
    ".github/agents/planner.agent.md",
    ".github/agents/architect.agent.md",
    ".github/agents/coder.agent.md",
    ".github/agents/tester.agent.md",
    ".github/agents/security-reviewer.agent.md",
    ".github/agents/documenter.agent.md",
    ".github/agents/release-manager.agent.md",
    ".github/instructions/enterprise.instructions.md",
    ".github/instructions/code.instructions.md",
    ".github/instructions/tests.instructions.md",
    ".github/instructions/docs.instructions.md",
    ".github/workflows/copilot-setup-steps.yml",
    ".github/workflows/validate-ai-orchestration.yml",
    ".github/copilot-instructions.md",
    ".github/pull_request_template.md",
    ".github/CODEOWNERS",
    "docs/ai/agent-orchestration.md",
    "docs/ai/security-policy.md",
    "docs/ai/runbooks/copilot-session-playbook.md",
    "scripts/validate-ai-orchestration.py",
    "AGENTS.md",
    "README.md",
    ".gitignore",
]

REQUIRED_AGENT_FIELDS = {
    "name",
    "description",
    "target",
    "tools",
    "user-invocable",
    "disable-model-invocation",
}

EXPECTED_TOOLS = {
    "planner": {"read", "search"},
    "architect": {"read", "search"},
    "orchestrator": {"read", "search", "agent"},
}

FORBIDDEN_TOOLS = {
    "orchestrator": {"edit", "execute"},
    "documenter": {"execute"},
    "security-reviewer": {"edit"},
}

NOT_IGNORED = [
    ".github/agents/",
    ".github/instructions/",
    ".github/copilot-instructions.md",
    ".github/workflows/copilot-setup-steps.yml",
    "AGENTS.md",
]


def parse_scalar(value: str):
    value = value.strip()
    if value in {"true", "false"}:
        return value == "true"
    if value.startswith("[") and value.endswith("]"):
        return ast.literal_eval(value)
    return value.strip('"').strip("'")


def parse_frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing opening frontmatter marker")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing frontmatter marker")
    data: dict[str, object] = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = parse_scalar(value)
    return data


def error(errors: list[str], message: str) -> None:
    errors.append(f"- {message}")


def validate_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            error(errors, f"missing required file: {relative}")


def validate_agents(errors: list[str]) -> None:
    for path in sorted((ROOT / ".github" / "agents").glob("*.agent.md")):
        try:
            frontmatter = parse_frontmatter(path)
        except ValueError as exc:
            error(errors, f"{path.relative_to(ROOT)}: {exc}")
            continue

        missing = REQUIRED_AGENT_FIELDS - set(frontmatter)
        if missing:
            error(errors, f"{path.relative_to(ROOT)} missing fields: {', '.join(sorted(missing))}")

        name = str(frontmatter.get("name", ""))
        target = frontmatter.get("target")
        tools = frontmatter.get("tools")
        if target != "github-copilot":
            error(errors, f"{path.relative_to(ROOT)} target must be github-copilot")
        if not isinstance(tools, list) or not tools:
            error(errors, f"{path.relative_to(ROOT)} tools must be an explicit non-empty list")
            continue

        tool_set = set(str(tool) for tool in tools)
        if name in EXPECTED_TOOLS and tool_set != EXPECTED_TOOLS[name]:
            error(errors, f"{name} tools must be {sorted(EXPECTED_TOOLS[name])}")
        for forbidden in FORBIDDEN_TOOLS.get(name, set()):
            if forbidden in tool_set:
                error(errors, f"{name} must not have {forbidden} tool")


def validate_gitignore(errors: list[str]) -> None:
    gitignore = ROOT / ".gitignore"
    if not gitignore.is_file():
        return
    lines = [line.strip() for line in gitignore.read_text(encoding="utf-8").splitlines()]
    ignored = [line for line in lines if line and not line.startswith("#") and not line.startswith("!")]
    for path in NOT_IGNORED:
        if path in ignored:
            error(errors, f".gitignore must not ignore {path}")


def validate_workflow(errors: list[str]) -> None:
    workflow = ROOT / ".github" / "workflows" / "copilot-setup-steps.yml"
    if not workflow.is_file():
        return
    text = workflow.read_text(encoding="utf-8")
    if not re.search(r"(?m)^  copilot-setup-steps:\s*$", text):
        error(errors, "copilot-setup-steps.yml must contain a job named copilot-setup-steps")


def main() -> int:
    errors: list[str] = []
    validate_required_files(errors)
    validate_agents(errors)
    validate_gitignore(errors)
    validate_workflow(errors)

    if errors:
        print("AI orchestration validation failed:")
        print("\n".join(errors))
        return 1

    print("AI orchestration scaffold validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

