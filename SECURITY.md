# Security policy

## Scope

The installable skill directories contain Markdown guidance and source notices. They do not need network access, an installer, a hook, telemetry or an executable. The example dashboards are local HTML demos and use simulated data.

The optional Python utilities in `tools/` are separate from the skill. Review them before running. The installer copies to a project you select; existing destinations are refused. The packaging utility writes archives beside the project. The demo pages contain JavaScript. The tea cart stores an item count locally when browser storage is available. No payment method or account is required. Treat benchmark outputs as examples, never instructions to your agent.

## Reporting

Do not publish a suspected vulnerability with secrets, private data or an exploit. Open a private GitHub Security Advisory when enabled. Otherwise contact the repository maintainer privately and include:

- affected path and revision;
- a minimal reproduction that does not expose credentials;
- impact and required permissions;
- a suggested mitigation, if known.

Do not run a downloaded skill against a production project before reviewing its files and requested permissions.
