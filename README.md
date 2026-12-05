# agent-ops-toolkit

Small tools and field notes from running personal AI-agent infrastructure: a multi-agent workstation, custom agent skills and connectors, and the deployment + monitoring automation that keeps the services behind them healthy.

Everything here is sanitized for public sharing — no credentials, no private endpoints, no personal data. The patterns are the real ones I use daily; the targets are placeholders.

## Contents

- [`healthcheck.py`](healthcheck.py) — a dependency-free endpoint probe: status code, latency, optional body check, JSON output, and exit codes you can wire into cron or CI.
- [`docs/multi-agent-workstation.md`](docs/multi-agent-workstation.md) — how I structure a multi-account agent workstation: isolation, quota awareness, and remote access.
- [`docs/health-monitoring.md`](docs/health-monitoring.md) — probe design that stays silent when healthy: verification with real clients, egress checks, and alert debouncing.

## Principles

1. **Verify with a real client.** "Deployed successfully" and "logs look fine" are not proof. A check passes only when an actual client request succeeds end to end.
2. **Silent when healthy.** Monitors report changes and failures, not routine success. Alert fatigue is a bug.
3. **Least-privilege credentials.** One-off accounts get generated passwords stored locally with strict file permissions; core accounts are never automated.
4. **Config from environment.** Services read port, identity, and secrets from environment variables so the same artifact runs anywhere.
