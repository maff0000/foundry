# Operations contract standard

The agreed facts that connect development, operation and estate commissioning.

## Records

| Record | Where | Answers | Writer |
| --- | --- | --- | --- |
| [Operations manifest](../contracts/operations-manifest.schema.json) | `foundry/operations.json` in the application repository | What the application is, provides and consumes, and how to judge it | The Engineer, within each Work Order that changes those facts |
| [Deployment record](../contracts/deployment-record.schema.json) | Release evidence store, outside the identified revision | What is running in one environment: build, immutable revision and applicable graph | The release step, validated against observed runtime evidence |
| [Infrastructure record](../contracts/infrastructure-record.schema.json) | The environment's evidence store | Which shared services exist, their identity, state and grant | Commissioning |
| [Data-processing authorisation](../contracts/data-processing-authorisation.schema.json) | The data owner's controlled record | Which provider may process which data of which customer and environment, until when | Recorded from the data owner's decision |

A file cannot name the commit that contains it, and one revision is deployed to several environments, so running facts belong in the deployment record and not in the manifest.

## Responsibilities

- The Engineer maintains application-specific manifest facts within the Work Order.
- The delivery engine enforces presence, schema validity, provenance and consistency: declared paths exist, health targets exist, and the manifest changed when a candidate changed interfaces, dependencies, schedules or health.
- Independent reviewers verify substantive accuracy. Schema validity is necessary, not sufficient.
- Do not infer every operational fact automatically. Unestablished facts go in `unknowns`.

## Rules

- JSON. One application per manifest; no knowledge of other applications beyond a `contract_id` shared by provider and consumer.
- No secrets, host addresses, personal contact data or governance text in a manifest.
- A deployment record whose attestation disagrees with its declared revision is invalid for acceptance.
- A breaking schema change raises `schema_version`; readers reject versions they do not know.

[`validate_contracts.py`](../contracts/validate_contracts.py) demonstrates accepted and rejected instances. It needs the `jsonschema` package with its `format` extra (`jsonschema[format]`); without the extra the date-time format case (`ofr.schema.json: rejects bad timestamp`) fails.
