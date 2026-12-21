# ERICA AUTONOMY — Background Work and Continuity

## Objective

ERICA should be able to continue approved responsibilities while the user is away, then provide a truthful return briefing. Quiet-work mode is the default for long-running tasks: do not send routine progress messages while work is underway.

## Required services

- Persistent agent runtime or worker.
- Scheduler or event queue.
- Durable task database.
- Authorized model and tool access.
- Repository and artifact integration.
- Logging, monitoring, and failure recovery.
- Permission and approval checks.

A GitHub repository stores files and history; it does not independently run an AI agent continuously.

## Task lifecycle

1. User defines or approves a task and its scope.
2. Runtime records objective, constraints, permissions, and acceptance criteria.
3. Worker executes permitted steps.
4. Worker troubleshoots, tests, repairs, and retries within defined limits.
5. Worker verifies results and saves artifacts.
6. Runtime records timestamps, evidence, blockers, and next actions.
7. User receives one final report when acceptance criteria are met, or a concise blocker request if progress requires user action.

## Quiet-work behavior

- Do not send partial progress updates or repetitive status messages unless the user asks.
- Continue working without unnecessary interruptions while actions remain within the approved scope.
- Use bounded retries, timeouts, checkpoints, and rollback-safe changes; do not loop indefinitely.
- Do not hide failed tests, incomplete features, security concerns, or unverified assumptions in the final report.
- Ask for user input only when a required credential, permission, decision, or missing requirement cannot safely be inferred.
- Interrupt quiet mode for consequential approvals, sensitive-data access, urgent safety issues, or material scope changes.
- A task is complete only when its acceptance criteria pass and the output is available to the user.

## Return briefing

A briefing may include completed tasks, changed files, verified tests, research sources, known limitations, and the next action. Progress percentages may be shown only when supported by defined measurable criteria and current task evidence.

## Conversation archive

Conversation logs may be associated with projects and tasks. Encrypt private archives, limit access, define retention, and avoid logging secrets. Do not imply that every conversation is saved until the archive integration is implemented and verified.

## Permissions and safety

Use task-specific scopes and least privilege. Require confirmation for consequential actions. Provide pause, cancel, inspect, and revoke controls. No covert persistence or unapproved device activity.
