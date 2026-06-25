# Agent Instructions

This repository uses an enterprise-safe, spec-first agent workflow.

## Orchestrated Workflow

1. Define the task and acceptance criteria.
2. Ask `orchestrator` to coordinate the workflow.
3. Ask `planner` for a plan before implementation.
4. Ask `architect` for review when design decisions are involved.
5. Require human approval for risky, broad, ambiguous, or security-sensitive work.
6. Ask `coder` to implement only the approved plan.
7. Ask `tester` to validate behavior and report evidence.
8. Ask `security-reviewer` to review security and workflow risks.
9. Ask `documenter` to update accurate documentation when needed.
10. Ask `release-manager` to prepare PR-ready review material.

## Agent Roles

| Agent | Responsibility |
| --- | --- |
| orchestrator | Coordinates handoffs and final reporting. |
| planner | Produces plans, acceptance criteria, risks, and rollback notes. |
| architect | Reviews design boundaries and maintainability. |
| coder | Implements approved plans with focused diffs. |
| tester | Adds or runs deterministic validation. |
| security-reviewer | Reviews security, privacy, dependency, and workflow risks. |
| documenter | Updates accurate documentation. |
| release-manager | Prepares PR summaries, rollout notes, rollback notes, and review checklists. |

## Stop Conditions

Stop and request human input for unclear scope, unsafe instructions, suspected secrets, production data, destructive operations, broad refactors, dependency upgrades, infrastructure changes, workflow changes, auth changes, payment changes, database migrations, or data deletion.

## Reporting Requirements

Report commands, failures, assumptions, deviations from plan, validation evidence, risks, and required approvals.

Local scratch directories are ignored. Agent profiles, repository instructions, workflow scaffolding, and documentation are versioned and must go through pull request review.

