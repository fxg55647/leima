# Witness App — Mobile Evidence Collection for Leima

A lightweight Android application for producing cryptographically anchored evidence from web sessions. The user browses normally inside the app's built-in browser; at any point they can capture an evidence package — a screenshot, page metadata, SSL certificate details, and a browsing trail — and submit it to Leima for permanent stamping.

The app is not a general-purpose browser. It is a purpose-built evidence collection tool that happens to render web pages.

---

## What it produces

A single capture session produces an evidence package:

```
evidence_package/
├── screenshot.png          (SHA-256: abc123...)
├── metadata.json
│   ├── url
│   ├── timestamp
│   ├── https_certificate   (subject, issuer, validity, fingerprint)
│   ├── browsing_trail      [{url, entered_at, left_at}, ...]
│   ├── app_commit          "a3f9c21"
│   └── app_commit_url      "github.com/fxg55647/leima-witness/commit/a3f9c21"
└── package.sha256          (hash of the complete package)
```

The package hash commits to the exact state of both the screenshot and the metadata at the moment of capture. Neither can be altered without invalidating the hash.

The package is submitted to Leima's `/api/stamp` endpoint. Leima analyses the content, produces a verdict, and returns a permanent Arweave stamp. The result is an independently verifiable record: this URL, this page, this certificate, this moment.

---

## How it works

### Browser layer — Android WebView

The app uses Android's built-in WebView component — the same rendering engine as Chrome, maintained automatically as part of Android system updates. The app does not maintain a browser; it hosts one.

WebView exposes hooks that let the app observe what the browser sees. Navigation callbacks and PixelCopy are invisible to the page; any JavaScript the app runs inside the page (DOM capture) is observable by that page.

**URL and navigation tracking.** `WebViewClient.onPageStarted` and `onPageFinished` record every navigation event — URL, timestamp of entry, timestamp when the page finished loading. The browsing trail is built from these events automatically, with no action required from the user.

**SSL certificate capture.** `WebView.getCertificate()` returns the certificate of the page currently shown. The app extracts subject, issuer and validity period and includes these in `metadata.json`. (`WebViewClient.onReceivedSslError` only fires on certificate errors, and the app never bypasses those.) It does not expose the full chain or the trust anchor. For bank and financial institution pages, the certificate ties the captured page to a specific verified domain identity.

**Screenshot.** `PixelCopy` captures the exact rendered state of the WebView at the moment the user initiates a capture — what is visible on screen, at full resolution, including content rendered by JavaScript. This is the same image the user sees; the app cannot render a different view for the capture than what the user is looking at.

### Integrity layer — app commit hash

At build time, the current git commit hash is injected into the compiled application:

```
BuildConfig.GIT_COMMIT = "a3f9c21"
```

Every evidence package includes this value and a direct link to the corresponding commit on GitHub. Anyone reviewing the package can verify exactly which version of the app produced it, and inspect that version's source code directly. The app cannot misrepresent its own version.

### Signing layer — Android hardware keystore

On first run, the app generates a signing key inside the Android hardware keystore (TEE — Trusted Execution Environment). The key never leaves the secure hardware; the app can request signatures using it but cannot export or read the key itself.

Every evidence package is signed with this key before submission to Leima. The signature proves the package originated from this specific app instance on this specific device.

**Key Attestation.** Android's Key Attestation mechanism allows the app to prove to Leima's server that the signing key was generated inside hardware — not in software, not in an emulator, not on a rooted device running a modified app. Leima verifies the attestation certificate chain before accepting a signed package. A fabricated package submitted directly to the API, bypassing the app, would either lack a valid hardware-backed signature or produce a signature that fails attestation.

This closes the loop on the most realistic attack: a technically motivated user who reverse-engineers the app's API and sends fabricated data directly to Leima. Without a hardware-backed key that passes attestation, they cannot produce a package that Leima will accept as originating from the Witness App.

---

## Open source — why it matters for trust

The app's value depends on the claim that it does not manipulate what it captures. That claim is only credible if the source code is publicly readable.

The git commit hash in every evidence package is a direct link to the exact source that produced it. A reviewer can read the code, confirm that the screenshot is taken before any processing, that the metadata is assembled from WebView callbacks and not from user-editable fields, and that no network call is made before the package is hashed and signed.

**F-Droid distribution.** F-Droid builds Android apps directly from source code and publishes the resulting APK with its own signature. A user who installs the Witness App from F-Droid can verify that the installed binary was compiled from the published source — not from a modified version that the developer compiled privately. For an evidence collection tool, this is meaningfully stronger than Play Store distribution, where the developer controls the uploaded binary.

---

## Use cases

The app is designed for everyday business evidence — situations where a credible, tamper-proof record is useful but where the overhead of formal legal process is disproportionate.

**Freelancer and contractor documentation.** A project scope visible on a client portal, a rate confirmation in a web-based tool, an approval given through a project management system — captured and stamped at the moment it appears, before any dispute arises.

**Tenancy and housing.** A rental listing as it appeared when an application was submitted, an online condition report, a landlord's communications through a property management portal.

**Insurance claims.** A product listing as it appeared at the time of purchase, a service booking confirmation, an online valuation — evidence of the pre-loss state of an asset or the terms under which a service was provided.

**Financial standing.** A bank account balance visible to the account holder — stamped via the app and submitted to a landlord, a credit applicant, or a counterparty who needs to verify financial standing without receiving bank credentials. The SSL certificate ties the capture to the bank's verified domain; the timestamp establishes when it was taken; the Leima stamp makes both permanent.

**Light due diligence.** A company's publicly visible financials, a supplier's website at the time of negotiation, a contractor's stated credentials — captured as part of a lightweight pre-engagement record.

---

## Trust model

The evidence package proves:

- **What was visible** — the screenshot shows the rendered page content at the moment of capture, taken by the app before any processing
- **Where it came from** — the URL and SSL certificate tie the content to a specific verified domain
- **When it was taken** — the timestamp is assigned at the moment of capture, not editable by the user
- **Which app version produced it** — the commit hash links to auditable source code
- **That it has not been altered** — the package hash covers both the screenshot and the metadata; any change invalidates it
- **That it came from a real device** — the hardware-backed signature and Key Attestation establish the origin

The app does not prove:

- That the content shown is factually accurate — a bank could theoretically show a user false information; Leima's AI analysis of the package is a signal, not a guarantee
- That the device itself was not compromised at the OS level before the capture — this is the residual trust assumption of any mobile attestation system

For the use cases the app targets, these residual risks are at the level of a bank or state institution actively deceiving a specific user — a different category of threat than the everyday scenarios the app is designed for.

---

## Integration with Leima

The Witness App integrates with Leima as a source type. The evidence package is submitted to `/api/stamp` with `source_type: "web_capture"`. Leima:

1. Verifies the hardware-backed signature and Key Attestation chain
2. Confirms the package hash is intact
3. Analyses the screenshot and metadata — what the page shows, what the certificate establishes, what the browsing trail indicates
4. Returns a stamped verdict and Arweave manifest

The manifest can be shared as a link, exported as a PDF, or embedded in a document as a QR code pointing to the Arweave record.

---

## Open questions

- **Sharing format.** PDF export, shareable link (`leima.io/v/{tx}`), or QR code for printed documents — likely all three, with the shareable link as the primary path.
- **RFC 3161 timestamping.** A trusted third-party timestamp authority could be added as an additional anchor alongside the Arweave stamp. Useful if a counterparty does not accept Arweave as a trusted source but recognises RFC 3161. Adds cost and a dependency; to be evaluated based on demand.
- **Session recording vs. single capture.** The current design captures a single moment. A continuous session recording mode — capturing frames and metadata throughout a browsing session, producing a trail rather than a snapshot — is a natural extension, particularly for the due diligence and financial account verification use cases.
- **iOS.** WKWebView on iOS offers similar capabilities. A cross-platform implementation would significantly expand the addressable user base, at the cost of maintaining two codebases.
- **User-installed root CA attack.** Android allows users to install custom root certificates, enabling a MITM proxy to serve fabricated content on any domain with a certificate that appears valid. The app should inspect the certificate chain's trust anchor and reject or flag captures where the chain terminates at a user-installed root rather than Android's system certificate store. This is detectable via Android's `X509Certificate` and trust manager APIs and should be treated as a hard block rather than a warning.
- **Modified APK.** A user who builds a custom version of the app from source could remove the signing and attestation logic and submit fabricated packages directly. Key Attestation establishes that the signing key was generated in hardware, but does not by itself prove the attesting app is the official build. Leima should verify `attestationApplicationId` in the attestation record — which includes the app's signing certificate — to confirm the package originated from an APK signed with the official Witness App key, not a custom build.
