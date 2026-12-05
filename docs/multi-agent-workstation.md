# Multi-agent workstation notes

How I run several AI assistants as one personal workstation, without the accounts stepping on each other.

## Layout

- **One slot per account.** Each assistant account gets its own isolated browser/session slot with its own cookies, so logins never bleed across accounts and a problem in one slot doesn't take the others down.
- **Quota awareness per slot.** Each account has its own usage window and reset time. The workstation view shows remaining quota per slot, so work goes to the account that can actually finish it.
- **Direct network by default.** Slots run on the system network unless a task needs otherwise; per-slot proxies exist but stay off until there's a reason.
- **Remote access over a private mesh.** The workstation lives on an always-on mini PC at home. From my phone I reach it over a WireGuard-based mesh VPN, so the full setup is available anywhere without exposing anything to the public internet.

## Operating rules that earned their keep

1. **Log in one account at a time, verify, then move on.** Batch logins make failures impossible to attribute.
2. **The human types passwords and codes.** Automation prepares everything up to the credential step; credentials are entered by hand, once, and never pass through chat or scripts.
3. **Verify isolation after setup.** After adding a slot, confirm it shows the right account, the right quota, and an independent session before trusting it with work.
4. **Sync features stay off in round one.** Anything that merges state across accounts gets enabled only after the isolated setup is proven stable.
5. **Concurrency has a cost.** Running many accounts hard from one IP can trip platform risk controls. Sequential switching is boring and stable; treat parallel group runs as an experiment, not the default.

## Why bother

A single assistant account is a single point of failure: quota resets, rate limits, and session hiccups all stall work. A small fleet with clear isolation turns those into routing decisions instead of outages.
