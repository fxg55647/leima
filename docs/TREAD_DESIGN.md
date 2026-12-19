# TREAD design decision 001 — A replacement cannot clear its own warning

**Status** — Security invariant, 2026-12-19. Applies to the browser, API, review gate, release workflow, scheduled checker and published history.

**The operator is inside the threat model.** Someone allowed to deploy Leima can be the person a user needs protection from. The most valuable warning may arrive while the old tab still runs and before the replacement takes over.

## The regression to prevent

1. A user opens release A and trusts its checker.
2. A observes a release signal for B. A recent scheduled sample still says A matches GitHub. Warn now.
3. B takes over. Both application endpoints report success, with fresh timestamps and matching commit IDs. Keep the observation visible in A.
4. The user closes the dialog. Keep the bar warning. Only an explicit user decision after external inspection can accept the event.

A reload can deliver B's own checker. Same-origin storage helps an honest client survive a reload, but B can overwrite it. A first visit has no trusted history. Even an old tab still depends on receiving a signal. A malicious operator can skip it, and browsers can suspend polling.

## Who controls the evidence?

| Compromised component | What becomes unreliable | What may still help |
|---|---|---|
| Application or deployment account | HTML, bar, both JSON endpoints, review service, local storage accessed by new code | Earlier observations, direct GitHub checks and provider metadata if those remain independent |
| Vercel project administration | Builds, environment, routing, dispatch and application secrets | GitHub history and separately retained observations, subject to the permissions of any exposed tokens |
| Hosting provider itself | Even the reported deployment ID can be false | Earlier records establish earlier claims only. Execution is outside TREAD's scope. |
| GitHub administration | Branches, reviewer workflow, Actions, Pages, publication credentials and future script updates | A pinned client and previous records, plus independently obtained provider history |
| Both control planes | All current reports can agree on a false story | Previously retained evidence can show a change. Current integrity remains unknown. |

Two endpoints on the same origin count as one authority. A separately installed userscript can read GitHub and store its baseline outside page storage. Its dialog still lives in the page DOM. A stronger independent observer would need its own trusted update path, clock, retained history and warning surface outside the page.

## Rules for changes

1. Surface incoming signals even when cached evidence is healthy. A pre-deploy signal grants no authorization. Never infer production safety from a server claiming to be a preview.
2. Bind testing, review and publication to the same full commit. An error, ambiguous verdict, missing review or different rules cannot authorize release. An automated verdict still depends on the review service and the material it actually inspected.
3. Keep the facts separate. Compare production and main only when both IDs exist. A failed aggregate, delayed poll or unavailable API alone cannot establish a mismatch. Show concurrent reasons and prioritize danger.
4. Require recent evidence. The browser checks sample age independently of poll time. The scheduler checks the previous published sample, never its own running job. A successful upload after a gap cannot reconstruct the missing interval.
5. Keep observed incidents until explicit acceptance. Dismissing a dialog, waiting, reloading honest code or receiving a clean response cannot accept a changed baseline. Acknowledging one incident must not suppress a later one.
6. Treat green as a limited report of agreement. A replacement can forge even a complete response. Never use the bar as independent authorization to disclose sensitive information.

## Implementation and diagnosis

| Question | Evidence to inspect |
|---|---|
| Was the tested commit reviewed? | Compare `deploy.yml` checkout, request ID, staging review run, returned commit and rules, and the SHA pushed to main. Diverged branches must be reconciled before testing. |
| Did monitoring run? | Compare Vercel invocation logs for `/tread-cron`, dispatch responses, Actions event types, run IDs and published UTC timestamps. A 204 acknowledges dispatch only. The five-minute fallback can mask a broken minute trigger. |
| Why is a result unknown? | Inspect GitHub HTTP status, token permissions, rate-limit headers and network errors without logging secrets. `github_authed` reports token presence. Dispatch needs `GITHUB_DISPATCH_TOKEN`. Tree access and Actions access are separate. |
| Was history retained? | Check `gh-pages/status.json`, the rolling 500-entry `status-log.jsonl`, branch history and individual archive receipts. Publication can fail. The rolling log needs a pre-existing readable file. Preserve relevant records separately. |
| Which code owns the decision? | `tread_check.py` produces the sample. `main.py` relays it and checks live signals. `templates/base.html` combines evidence and retains observations. `tread.user.js` checks GitHub separately. |

The public tree retry is off by default. With `TREAD_PUBLIC_TREE_FALLBACK=1`, a credential access error can trigger a read of the same public tree without credentials. This can hide a broken token if logs are ignored. It adds no independent witness and grants no review or dispatch permission. Never retry a known rate limit this way.

**Incident note, 2026-12-19.** The reported samples at 01:18 and 06:23 UTC were over five hours apart. The old checker could count its own run. The old review workflow could return success for an error body. Those code paths explain misleading results. They do not establish why a specific dispatch was missed or why the tree request failed. Correlate provider logs before attributing either to a release.

## Change control

Keep this decision as the historical baseline. For a change to an invariant, propose a numbered successor with the affected adversary, a concrete before/after timeline, the evidence still trusted, regression tests and an explicit human review decision. Link the successor here. Routine implementation changes should preserve the scenarios above. This convention cannot constrain a repository administrator by itself.

Run from the repository root with development dependencies and Playwright Chromium installed.

```sh
python -m pytest -q tests/test_tread_monitor.py tests/test_tread_script.py tests/browser/test_tread_ux.py
```

The tests exercise API failures, publication gaps, the review response parser, changed baselines and a simulated server replacement. They do not establish production scheduler health or protect a tab after hostile code takes control.
