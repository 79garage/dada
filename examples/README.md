# Examples

What a session looks like. Output is shortened.

## First request after install

```
> add a /health endpoint that returns the app version

dada is set up with defaults (balanced, focus mode off). Say "dada setup" to change models or budgets.
dada: feature · S · budget ~20k · main: medium (now sonnet) · subagents: none

Added GET /health returning {"status":"ok","version":"2.4.1"} (src/routes/health.ts).
Evidence: curl localhost:3000/health → {"status":"ok","version":"2.4.1"}; npm test → 212 passed
Not checked: behind the production load balancer.
```

## A larger feature (questions, then plan)

```
> let teams share dashboards with read-only links

dada: feature · L · budget ~250k · main: large (now opus) · subagents: up to 3 (small) · review: large

Q1 - Link expiry: never, 30 days, or chosen per link?
-> chosen per link, default 30 days
Q2 - Revoking: per link, or all links of a dashboard at once?
-> per link
Q3 - Who can create links: any member, or admins only?
-> any member with edit rights

(after answers) One-page plan: two options, risks, phases, test seams. Approve, change, or stop?
```

## Debugging

```
> checkout sometimes charges twice

dada: debug · M · budget ~150k · main: large (now sonnet, suggest switching to opus)
Loop: scripts/double-charge.sh runs 200 parallel checkouts → 7 double charges (red).
Hypotheses: 1) retry without idempotency key 2) webhook processed twice 3) ...
Fixed: idempotency key on the charge request. Loop: 0 of 200 (green). Regression test added.
```

## Review with debt

```
> /dada-review debt

src/cache.ts:12, in-memory cache. ceiling: one process. upgrade: when we run more than one instance.
src/export.ts:88, loads whole file in memory. ceiling: files under 50 MB. upgrade: no-trigger
2 markers, 1 with no trigger.
```

## Focus mode

```
> /i-have-adhd
Focus mode on.
```
