# Architecture

## 1. Purpose

AVARE MEDIA AI is intended to connect three related but independently responsible capabilities:

1. **OIP (Opportunity Intelligence Platform):** market, trend, and opportunity signals.
2. **Social Media Agent:** client/brand context, account and competitor analysis, audience understanding, strategy, and content planning.
3. **Social Media Automation:** content-production workflows, review/approval, and automation orchestration.

The goal is a coordinated product, not a forced merger of all source code into one large module.

## 2. Logical layers

### Shared core — initial foundation implemented

The public repository now includes a small, dependency-free Python package (`avare_core`) with versioned data contracts and unit tests. It currently validates:

- OIP opportunity signals;
- social metric snapshots with explicit manual/API/import provenance;
- automation tasks with an optional named-human approval gate;
- audit records for consequential actions.

This is a contract foundation only, not a complete identity, orchestration, storage, or security platform. Further shared-core capabilities remain planned.

The broader shared core is expected to provide cross-cutting capabilities:

- configuration and environment validation;
- task and workflow coordination;
- identity, authorization, and tenant boundaries;
- common event and data contracts;
- audit records and approval state;
- provider selection and fallback policy;
- reporting and export conventions.

These are architectural targets, not claims that the full shared core is already implemented.

### OIP

OIP owns opportunity discovery and assessment. It should expose normalized opportunity signals and analysis results through a documented interface. Its scoring and confidence logic remain within the OIP domain.

### Social Media Agent

The Social Media Agent owns client and brand context, social-account metrics, competitor and audience records, strategy generation, content calendars, and client-facing analysis. Manual metrics must be labeled as manual; heuristic analysis must not be represented as official platform analytics.

### Automation

Automation owns production workflow coordination, media processing, scheduling preparation, and status transitions. Publishing to external platforms must remain behind explicit human approval and use supported official integrations.

## 3. Integration approach

Integration should proceed incrementally:

1. Audit each source repository, its tests, dependencies, license obligations, and secret-handling.
2. Agree on versioned schemas and stable interfaces before moving code.
3. Integrate one module at a time behind adapters.
4. Preserve each module's domain logic and tests.
5. Add end-to-end tests for cross-module workflows.
6. Publish only code and assets cleared for public distribution.

No source repository is automatically mirrored by this architecture document.

## 4. Security and privacy requirements

- Never commit API keys, passwords, OAuth tokens, private keys, or production environment files.
- Keep example configuration limited to placeholder values.
- Enforce tenant/client data isolation at every storage and query boundary.
- Apply least-privilege access to integrations.
- Record sensitive workflow transitions and human approvals.
- Do not publish customer data, private prompts, internal agent instructions, or operational secrets.
- Review Git history, not only the current working tree, before any source code is made public.

## 5. Capability-status language

Project documentation must distinguish:

- **Implemented:** present in the public repository and verified by tests or reproducible steps.
- **In development:** actively being built but not yet complete.
- **Planned:** architectural intent or roadmap item.
- **Manual / heuristic / demo:** not an automated live integration or validated production capability.

Do not describe planned or demo capabilities as production-ready.
