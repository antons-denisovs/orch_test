# Copilot Instructions

This repository is currently empty and contains only the initial AI-agent orchestration scaffold. No application stack has been selected.

## Enterprise Behavior Rules

- Plan before implementation.
- Keep diffs minimal, focused, and reviewable.
- Work in an isolated branch or workspace; do not work directly on `main`.
- Provide validation evidence for implementation changes.
- Require security review for sensitive areas.
- Update documentation for user-facing behavior, API, configuration, or operational changes.
- Do not introduce secrets, credentials, tokens, production data, private endpoints, or customer data.
- Do not perform broad refactors without explicit approval.
- Stop when requirements are ambiguous, unsafe, or outside scope.

## Known Build and Test Commands

- No application stack selected yet.
- Update this section immediately after choosing the stack.

## Agent Orchestration Workflow

Use the orchestration flow documented in [docs/ai/agent-orchestration.md](../docs/ai/agent-orchestration.md). The default handoff is:

`orchestrator -> planner -> architect -> coder -> tester -> security-reviewer -> documenter -> release-manager`

