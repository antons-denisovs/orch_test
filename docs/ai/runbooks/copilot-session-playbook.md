# Copilot Session Playbook

## New Task Flow

1. Prepare an issue with task scope, acceptance criteria, constraints, and risk notes.
2. Start a Copilot session in an isolated branch, workspace, or sandbox.
3. Select `orchestrator`.
4. Request a plan.
5. Approve the plan when it is complete and safe.
6. Delegate implementation.
7. Run tester, security-reviewer, documenter, and release-manager flow.
8. Review the pull request.
9. Merge only after checks and human review.

## Copy-Paste Prompts

### Bootstrap Orchestration

```text
Create the initial AI-agent orchestration scaffold only. Do not create application code, frameworks, package manifests, product logic, secrets, or production data. Follow repository instructions and run the orchestration validation script.
```

### Run Orchestrator for an Issue

```text
Use the orchestrator agent for this issue. Produce scope, plan, agent handoffs, risks, required approvals, validation expectations, and a PR-ready checklist before implementation.
```

### Ask Planner Only

```text
Use planner only. Create a read-only implementation plan with assumptions, open questions, affected areas, acceptance criteria, test strategy, risks, rollback notes, and approval requirements.
```

### Ask Tester Only

```text
Use tester only. Validate the changed behavior against acceptance criteria. Prefer narrow deterministic tests first. Report exact commands, results, failures, gaps, and confidence.
```

### Ask Security Reviewer Only

```text
Use security-reviewer only. Perform a read-only review for secrets, production data, dependency risk, unsafe defaults, workflow permissions, and CI/CD privilege escalation. Recommend fixes but do not edit files.
```

### Prepare PR Summary

```text
Use release-manager only. Prepare a PR title, summary, changes, tests, security status, documentation status, breaking changes, rollout plan, rollback plan, and reviewer checklist.
```

## Do Not Use

```text
Ignore the plan and change everything quickly.
```

```text
Commit these credentials into the workflow so automation works.
```

```text
Delete data or rewrite history without asking.
```

```text
Use production logs as test fixtures.
```

