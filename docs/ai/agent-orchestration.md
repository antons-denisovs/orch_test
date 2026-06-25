# Agent Orchestration

## Overview

This repository defines a safe, reviewable AI-agent workflow for enterprise delivery. The scaffold is governance-only: it contains custom agent profiles, repository instructions, validation, documentation, and workflow scaffolding. It does not create application code or configure MCP servers.

## Flow

```mermaid
flowchart LR
    A[Task Intake] --> B[orchestrator]
    B --> C[planner]
    C --> D[architect]
    D --> E{Human approval needed?}
    E -->|Yes| F[Human approval]
    E -->|No| G[coder]
    F --> G
    G --> H[tester]
    H --> I[security-reviewer]
    I --> J[documenter]
    J --> K[release-manager]
    K --> L[PR-ready report]
```

## Roles

| Agent | Role | Primary Output |
| --- | --- | --- |
| orchestrator | Coordinates handoffs and final reporting. | PR-ready report |
| planner | Creates plan, acceptance criteria, risks, and rollback notes. | Implementation plan |
| architect | Reviews boundaries, tradeoffs, compatibility, and operations. | Architecture recommendation |
| coder | Implements only approved plans. | Focused diff and command evidence |
| tester | Adds or runs deterministic validation. | Test evidence and gaps |
| security-reviewer | Reviews security, privacy, dependency, and workflow risk. | Findings and required fixes |
| documenter | Updates accurate docs. | Documentation changes and gaps |
| release-manager | Prepares PR and release material. | PR title, summary, checklist, rollout, rollback |

## Handoff Contracts

- Every handoff must include task scope, acceptance criteria, constraints, risks, and required approval status.
- Implementation handoffs must include the approved plan.
- Testing handoffs must include changed files and expected behavior.
- Security handoffs must include workflow, dependency, data, and permission changes.
- Release handoffs must include validation evidence, security status, documentation status, risks, rollout notes, and rollback notes.

## Recommended Workflow

1. Create an issue with scope and acceptance criteria.
2. Start a Copilot session in an isolated branch, workspace, or sandbox.
3. Use `orchestrator`.
4. Approve the plan.
5. Implement only the approved plan.
6. Test.
7. Run security review.
8. Update documentation.
9. Open and review a pull request.

## Plan Mode and Implementation Mode

Use plan mode when the scope is ambiguous, risky, broad, or security-sensitive. Move to implementation only after a human approves the plan and acceptance criteria.

## Adding Future Agents

Add future agents under `.github/agents/` with frontmatter, least-privilege tools, output contracts, stop conditions, and security boundaries. Update `scripts/validate-ai-orchestration.py` when new mandatory constraints are introduced.

## Adding Future MCP Servers

Document future MCP server needs before configuration. Do not put secrets, tokens, credentials, private endpoints, or environment-specific values in repository files. Use platform-approved secret stores and least-privilege access.

