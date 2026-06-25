# AI Agent Security Policy

## Core Rules

- Do not place secrets, tokens, credentials, production data, private endpoints, customer data, or real organization names in repository files.
- Use placeholders for enterprise-specific ownership and environment values.
- Use least-privilege tools for every agent.
- Require human approval for risky or security-sensitive work.
- Keep validation evidence, risks, and approval status traceable.

## Least Privilege Model

Agents receive only the tools required for their role. Read-only agents must not edit files. Documentation agents must not execute commands. Security reviewers must recommend fixes without editing files.

## Secrets Policy

If an agent exposes or suspects a secret:

1. Stop work immediately.
2. Do not copy or repeat the secret.
3. Notify a human reviewer.
4. Follow the enterprise incident process.
5. Rotate or revoke the credential outside the repository workflow.

## Production Data Policy

Do not use production data in prompts, tests, logs, documentation, fixtures, or generated output. Use synthetic placeholders.

## Workflow and CI Approval Policy

Workflow changes require human review. CI jobs should default to read-only permissions and avoid unapproved dependency installation.

## Dependency Change Policy

Dependency upgrades or new package managers require explicit approval, risk notes, and validation evidence.

## Destructive Operation Policy

Do not perform destructive operations unless a human explicitly approves the exact operation, scope, and rollback path.

## Human Approval Gates

Human approval is required for security-sensitive changes, workflow changes, dependency upgrades, infrastructure changes, database migrations, auth changes, payment changes, data deletion, broad refactors, or ambiguous scope.

## Review Checklist

- [ ] No secrets or production data introduced.
- [ ] Agent tools follow least privilege.
- [ ] Workflow permissions are minimal.
- [ ] Validation evidence is included.
- [ ] Risks and rollback notes are documented.
- [ ] Required human approvals are recorded.

