# TREAD — Transparent Record of Evaluation, Attestation and Deployment

TREAD helps you decide when to **stop sending sensitive documents**, even if the person deploying Leima is the threat. An administrator with legitimate access can change both the service and the warning bar you rely on.

Imagine you opened Leima at 10:00. At 10:02 your trusted tab sees a deployment starting. At 10:03 the replacement server says everything is fine. **Keep the old tab open, pause uploads and check outside Leima.** Reloading can replace the very code that warned you. The new server's answer cannot explain what happened during the change.

---

## What to do when the bar changes

| Observation | Meaning and action |
|---|---|
| Deploy incoming or deploying | A change may be imminent. Save the time and commit if available. A routine release can look the same as a takeover. |
| Verification stale, incomplete or unavailable | There is insufficient recent evidence. Check the last sample time, even if the page itself just refreshed. |
| Monitoring interrupted | There is a gap in observations. Inspect the missing interval even after monitoring resumes. |
| Commit mismatch | Two reported commit IDs differ. Check the release timeline. A difference alone does not establish malicious intent. |
| Unauthorized deploy or changed monitor files | Check the deployment source, review result and changes to the checker before accepting a new baseline. |
| Deploy matches git | The page reports agreement for a recent sample. A compromised page can display the same message. |

Closing a dialog only hides it. Accept a change only after checking the evidence. A first visit has no prior local baseline. Preview results cannot establish production integrity.

## Checking deployment status

1. From a separately trusted browser or tool, open the [published sample](https://github.com/fxg55647/leima/blob/gh-pages/status.json) and [recent log](https://github.com/fxg55647/leima/blob/gh-pages/status-log.jsonl). Compare UTC times on both sides of the event. Look for missing samples, including gaps longer than ten minutes.
2. Compare the full production and expected commit IDs with [main](https://github.com/fxg55647/leima/commits/main/). Inspect the [review for that commit](https://github.com/fxg55647/leima/actions/workflows/code_review.yml), its verdict and the workflow definition. A green polling job can still have failed to publish.
3. If repository control is in doubt, compare with a copy or transaction you trusted before the change. If the time interval or the change remains unexplained, keep sensitive submissions paused.

## How Leima implements TREAD

- **Before rollout** the deployment workflow tests staging, signals the running service and requests review. Signals are best effort. A release can be missed between polls or bypass the workflow entirely.
- **In an open tab** the bar polls `/version` and `/tread-monitor` every ten seconds and on return to the tab. One relays a scheduled sample. The other checks current signals and monitored file IDs. Both depend on Leima.
- **Outside the application** one GitHub workflow, `tread.yml`, compares Vercel production metadata with GitHub. Vercel is configured to request a run every minute and GitHub schedules one every five minutes. Neither interval guarantees delivery. Publication to GitHub Pages and archival to Arweave can fail separately.

Read the [TREAD design decision](https://github.com/fxg55647/leima/blob/main/docs/TREAD_DESIGN.md) before changing any check. It defines what each source can establish, how to investigate a gap and which behaviors the tests protect.

## Independent verification with verify.py

Use a previously trusted copy of [verify.py](https://github.com/fxg55647/leima/blob/main/verify.py). Run `python verify.py` with requests installed or `python verify.py <tx_id>` to compare against a record you selected earlier. Matching monitored files at two points cannot rule out intervening changes, missed deployments or changes to unmonitored code. Provider metadata cannot establish which instructions executed in memory.

---

## Independent browser check

An optional [userscript](https://github.com/fxg55647/leima/blob/main/tread.user.js) reads the GitHub tree and published sample directly on load and once a minute. Install a copy you have inspected. Its first complete tree becomes a local baseline. Inspect later differences before accepting them in the userscript manager menu. Dismissing a dialog leaves that baseline intact.

The script uses separate storage but draws its warning inside the page. A hostile page can hide it. Network failures, background tab suspension and a five-minute repeat warning cooldown also limit what silence means.

## Real-world incidents

The PHP git server compromise illustrates a limit. If malicious code reaches both the repository and production, a comparison can accurately report a match. The Picreel and Alpaca Forms incident illustrates another limit. Third-party scripts can change without any change to the application's deployment ID.

## Prior art and existing landscape

Source and build provenance tools such as Sigstore and SLSA address the path from source to artifact. [Code Verify](https://github.com/facebookincubator/meta-code-verify) illustrates independent checking of browser code. TREAD adds observations about the deployment reported by the host. None of these observations alone establish what a remote machine executed.

## What automated review can establish

The reviewer produces a judgment about the material it receives. It can miss code, misunderstand the policy or follow misleading instructions embedded in source files. A positive verdict is evidence about one review. It cannot prove compliance, complete file coverage or execution. Leima also hosts the review endpoint, so a compromised application can influence the next review.

## Adopting TREAD for any project

1. Identify who can change the server, release pipeline, monitor and warning surface. Decide which evidence survives each compromise.
2. Pin the policy and the commit under review. Refuse release on missing, malformed or conflicting evidence. Inspect [the review workflow](https://github.com/fxg55647/leima/blob/main/.github/workflows/code_review.yml) and adapt it to your trust boundaries.
3. Publish observations outside the application. Track previous successful publication times, gaps and archive failures. Test that a new report cannot erase an earlier incident.
4. Give users a way to check evidence outside the replacement page. Exercise the [replacement scenario](https://github.com/fxg55647/leima/blob/main/docs/TREAD_DESIGN.md) before relying on the result.

---

## Vision

These are proposals, separate from the current checks.

- **Independent review.** Move review outside the application operator's control and retain the evidence for each decision.
- **Browser extension.** Show incidents in trusted browser UI outside the page, with a separate update channel and persistent incident history.
- **Provider attestations.** Bind deployment statements to artifacts so observers can check what the provider claimed. Provider honesty remains an assumption.
- **Versioned consent.** Ask again when a new release changes where user data goes, how long it stays there or how it is processed.
- **Deployment freeze windows.** Publish a commitment to a specific release for a defined interval. Alert on any observed deployment during that interval, including an apparently legitimate fix.
