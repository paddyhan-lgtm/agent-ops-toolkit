# Health monitoring that stays quiet

Notes from monitoring a handful of small self-hosted services that AI agents depend on. The goal: hear about real breakage within minutes, and hear nothing the rest of the time.

## Probe with a real client

A green deploy log proves the process started, not that the service works. Every probe makes a real client request end to end — for HTTP services, a lightweight endpoint (a `204` health route is ideal); for proxied services, a request through the service that also verifies the egress identity matches what it should be.

Checks that have caught real problems:

- **Egress verification.** The response must come from the expected exit address/region, not just return success. A service can be "up" while silently routing through the wrong place.
- **Payload-size check.** Some gateways truncate large responses. Periodically fetch a multi-MB payload and confirm it arrives complete.
- **Negative checks.** Wrong credentials and tampered pins must be rejected. A service that accepts everything is not healthy, it's open.

## Alerting discipline

- **Silent when healthy.** A scheduled check that passes produces a log line, not a notification. Notifications are for state changes.
- **Debounce before paging.** A single failed probe triggers an immediate retest after a short wait; only a confirmed failure alerts. Transient network weather shouldn't wake anyone.
- **Attribute before concluding.** When a check fails, compare against a known-good target in the same run. If the control also fails, the probe's own network path is the suspect — not the service.
- **Log every round.** Each run appends a timestamped line: per-service result, latency, egress identity. When something does break, the log shows exactly when it changed.

## Cadence

- External checks every few hours from an independent vantage point.
- In-service self-checks more frequently, writing to a local status log the external check can read.
- Quota and expiry watches on a daily cadence, reporting only when a deadline or threshold needs a human decision.
