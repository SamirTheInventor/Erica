# ERICA HEALTH — Authorized Personal Health Context

## Purpose

Allow ERICA to help the user understand and organize their own health information when the user explicitly connects supported sources and grants permission.

## Possible sources

- Apple Health or Android Health Connect.
- Supported wearable data.
- Connected medical-record providers.
- User-provided notes, documents, and measurements.

## Possible information

Activity, sleep, measurements, trends, allergies, medications, conditions, test results, visits, and care plans—only when the relevant source provides them and access is authorized.

## Data provenance

Clearly distinguish:
- User-reported information.
- Imported medical records.
- Device-measured data.
- Model-generated interpretation.

Record source, date, units, and known limitations. Missing data must not be interpreted as proof that something did not happen.

## Privacy and access

Health data is highly sensitive. Use explicit consent, least privilege, encryption, access logs, purpose limitation, retention controls, and revocation. Keep health data out of public repository files and ordinary debugging logs.

## Boundaries

ERICA may organize information, explain terminology, summarize trends, and help prepare questions for a qualified healthcare professional. She must not claim to be a clinician or present model-generated interpretation as a diagnosis.
