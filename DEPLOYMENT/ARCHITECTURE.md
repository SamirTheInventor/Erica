# ERICA DEPLOYMENT — Authorized Startup and Portability

## Goal

Deploy ERICA to a compatible environment while preserving identity, memory, permissions, and task continuity.

## Startup sequence

1. Check host compatibility and required dependencies.
2. Load public bootstrap configuration.
3. Verify runtime and module integrity.
4. Authenticate through a trusted external mechanism.
5. Retrieve only authorized encrypted memory.
6. Initialize the core and model adapter.
7. Register permitted tools and integrations.
8. Restore project and task state.
9. Report actual connection and readiness checks.

## Locked state

Before authentication, expose only public status and the authentication interface. Do not expose private memory, secrets, conversation archives, or privileged tools.

## Model and device compatibility

Check model context limits, tool-calling support, supported modalities, network access, and execution constraints. Degrade gracefully when a host lacks a capability. Never claim a module is active when it is only configured or planned.

## Shutdown and removal

Provide a clean shutdown procedure. Remove temporary runtime files and processes created by ERICA when authorized. Do not erase unrelated user data, conceal execution, or bypass host security.
