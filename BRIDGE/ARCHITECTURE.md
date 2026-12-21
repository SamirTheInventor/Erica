# ERICA BRIDGE — Devices, Services, and Integrations

## Purpose

Provide a controlled connection between ERICA's model-independent core and authorized external systems.

## Integration categories

- Local computer and mobile-device capabilities.
- Files and repositories.
- APIs and connected services.
- Notifications and scheduling.
- Optional microphone, camera, and sensor inputs.
- Health and wearable sources through dedicated consent-based connectors.

## Adapter contract

Each integration should declare:
- Identity and version.
- Available operations.
- Required permissions and scopes.
- Input and output schemas.
- Data sensitivity.
- Whether an operation is read-only or mutating.
- Approval requirements.
- Error and audit behavior.

## Permission model

Use explicit, revocable, least-privilege permissions. Device availability does not imply authorization. Do not attempt to bypass operating-system permission prompts or security boundaries.

## Portability

Deployment onto a new device requires a compatible runtime, supported adapters, explicit authorization, secure credential provisioning, and a tested cleanup path. A single command may simplify installation, but cannot grant capabilities the host does not provide.

## Cleanup

On user request, stop ERICA-created processes and remove only temporary resources created by the deployment within the authorized scope. Preserve user-owned files and required audit records unless the user explicitly requests their deletion through a supported process.
