# ERICA AUTONOMY — Background Work and Continuity

## Objective

ERICA should be able to continue approved responsibilities while the user is away, then provide a truthful return briefing.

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
4. Worker verifies results and saves artifacts.
5. Runtime records timestamps, evidence, blockers, and next actions.
6. User receives a summary when returning or at an agreed interval.

## Return briefing

A briefing may include completed tasks, changed files, verified milestones, research sources, blockers, and the next action. Progress percentages may be shown only when supported by defined measurable criteria and current task evidence.

## Conversation archive

Conversation logs may be associated with projects and tasks. Encrypt private archives, limit access, define retention, and avoid logging secrets. Do not imply that every conversation is saved until the archive integration is implemented and verified.

## Permissions and safety

Use task-specific scopes and least privilege. Require confirmation for consequential actions. Provide pause, cancel, inspect, and revoke controls. No covert persistence or unapproved device activity.
