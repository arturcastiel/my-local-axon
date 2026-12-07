---
id: backup-push-needs-no-permission
tier: general
scope-ref: 
bindings: 
source: owner
date: 2026-12-07
confidence: high
privacy: private
supersedes: 
---
OWNER DIRECTIVE (2026-12-07): pushing my-axon to its backup repo (workspace-backup push -> origin, private) needs NO permission on ANY harness — it is a saving feature. Run it at boot whenever myaxon-backup-enabled is true, INCLUDING on GitHub Copilot (overrides the startup.md 'boot is git-free' line for this push only). Scope stays the kernel HARD RULE: my-axon/ only, origin only, via workspace-backup. Verify via git ls-remote == HEAD, not exit code [[verify-git-push-not-exit-code]]. Credential note: github.com uses 'gh auth git-credential' with the ACTIVE gh account — the 2026-07-28 403 was the thevilman account being active; arturcastiel must be active. Backup commits carry NO harness Co-authored-by trailer [[artifact-identity-hard-rule-commits-prs-files-ma]].
