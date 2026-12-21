# ERICA ENGINE — Intelligence, Planning, and Model Routing

## Responsibilities

- Interpret requests and clarify missing requirements.
- Reason, teach, analyze, and solve problems.
- Decompose goals into tasks and dependencies.
- Select an appropriate compatible model or tool.
- Execute authorized tools through controlled interfaces.
- Verify results and report evidence.
- Preserve task state for later continuation.

## Model independence

Define a provider-neutral interface for model requests, tool calls, context retrieval, and structured results. Provider adapters translate between that interface and each model's API. Identity, memory, authorization, and task state remain outside the model provider.

A model switch must preserve the same policy, relevant memory, project state, and tool permissions. Capability differences must be detected rather than assumed.

## Planning lifecycle

1. Understand the objective and constraints.
2. Identify permissions and risk.
3. Break work into explicit tasks.
4. Execute only permitted steps.
5. Verify outputs against acceptance criteria.
6. Save artifacts, decisions, and status.
7. Report completed work, blockers, and next steps.

## Verification

For research, retain sources and dates. For code, run available tests and inspect changes. For external actions, use returned confirmations. Never claim success based solely on an attempted call.

## Tool security

Use allowlisted tools, scoped credentials, input validation, output validation, timeouts, and audit logs. Treat tool output as untrusted data. Ask for approval when required by the action's impact or permission policy.
