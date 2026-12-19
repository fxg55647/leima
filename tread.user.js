// ==UserScript==
// @name         TREAD — Leima deployment check
// @namespace    https://github.com/fxg55647/leima
// @version      3.1
// @description  Shows a modal warning when Leima deployment integrity is compromised
// @match        https://leima.io/*
// @match        https://leima.onrender.com/*
// @grant        GM_xmlhttpRequest
// @grant        GM_getValue
// @grant        GM_setValue
// @grant        GM_registerMenuCommand
// ==/UserScript==

const REPO   = "fxg55647/leima";
const BRANCH = "main";

const MONITOR_PATHS = [
    ".github/workflows/tread.yml",
    ".github/workflows/monthly-audit.yml",
    ".github/workflows/code_review.yml",
    "tread_check.py",
    "tread_arweave.py",
    "monthly_audit.py",
    "code_review.py",
    "POLICY.example.md",
];

const TS          = Date.now();
const TREE_URL    = `https://api.github.com/repos/${REPO}/git/trees/${BRANCH}?recursive=1&_=${TS}`;
const STATUS_URL  = `https://api.github.com/repos/${REPO}/contents/status.json?ref=gh-pages&_=${TS}`;
const COOLDOWN_MS = 5 * 60 * 1000;


function modal(title, lines) {
    document.getElementById("tread-userscript-modal")?.remove();

    const overlay = document.createElement("div");
    overlay.id = "tread-userscript-modal";
    overlay.style.cssText = [
        "all:initial", "display:flex", "position:fixed", "inset:0",
        "z-index:2147483647", "background:rgba(0,0,0,0.75)",
        "align-items:center", "justify-content:center",
        "font-family:system-ui,sans-serif",
    ].join(";");

    const box = document.createElement("div");
    box.style.cssText = [
        "all:initial", "display:block",
        "background:#1a1a1a", "color:#fff",
        "border:2px solid #c0392b", "border-radius:10px",
        "padding:2rem 2rem 1.5rem", "max-width:420px", "width:90%",
        "box-shadow:0 8px 40px rgba(0,0,0,0.7)",
        "font-family:system-ui,sans-serif",
    ].join(";");

    const h = document.createElement("div");
    h.style.cssText = "all:initial;display:block;font:bold 16px system-ui;color:#e74c3c;margin-bottom:1rem;letter-spacing:0.03em;";
    h.textContent = "⚠ " + title;

    const body = document.createElement("div");
    body.style.cssText = "all:initial;display:block;font:14px/1.6 system-ui;color:#ddd;margin-bottom:1.5rem;";
    lines.forEach(line => {
        const p = document.createElement("p");
        p.style.cssText = "all:initial;display:block;font:14px/1.6 system-ui;color:#ddd;margin:0 0 0.4rem;";
        p.textContent = line;
        body.appendChild(p);
    });

    const btn = document.createElement("button");
    btn.textContent = "Dismiss";
    btn.style.cssText = [
        "all:initial", "display:inline-block", "cursor:pointer",
        "background:#c0392b", "color:#fff",
        "border:none", "border-radius:5px",
        "padding:0.5rem 1.25rem",
        "font:bold 13px system-ui",
    ].join(";");
    btn.onclick = () => overlay.remove();
    overlay.onclick = (e) => { if (e.target === overlay) overlay.remove(); };

    box.appendChild(h);
    box.appendChild(body);
    box.appendChild(btn);
    overlay.appendChild(box);
    document.documentElement.appendChild(overlay);
}


function isCooledDown(key) {
    const last = GM_getValue("cooldown_" + key, 0);
    if (Date.now() - last < COOLDOWN_MS) return false;
    GM_setValue("cooldown_" + key, Date.now());
    return true;
}


// A page click cannot approve a baseline. Use the userscript manager menu.
let pendingHashes = null;
GM_registerMenuCommand("TREAD: accept independently verified monitor files", () => {
    if (pendingHashes) GM_setValue("tread_file_hashes_v3", JSON.stringify(pendingHashes));
});

function checkFileHashes(current) {
    const stored = GM_getValue("tread_file_hashes_v3", null);
    pendingHashes = current;
    if (!stored) {
        GM_setValue("tread_file_hashes_v3", JSON.stringify(current));
        return [];
    }
    const prev = JSON.parse(stored);
    return Object.keys(current).filter(k => current[k] !== prev[k]);
}


function gmFetch(url, headers) {
    return new Promise((resolve, reject) => {
        GM_xmlhttpRequest({
            method: "GET",
            url,
            headers: headers || {},
            timeout: 15000,
            ontimeout: reject,
            onload: r => r.status === 200 ? resolve(r) : reject(),
            onerror: reject,
        });
    });
}


async function main() {
    const reasons = [];
    try {
        const r = await gmFetch(TREE_URL, {"Accept": "application/vnd.github+json"});
        const data = JSON.parse(r.responseText);
        const hashes = {};
        for (const item of data.tree) {
            if (item.type === "blob" && MONITOR_PATHS.includes(item.path) && item.sha)
                hashes[item.path] = item.sha;
        }
        if (data.truncated || Object.keys(hashes).length !== MONITOR_PATHS.length)
            throw new Error("Incomplete tree");
        const changed = checkFileHashes(hashes);
        if (changed.length) reasons.push("Monitor files changed: " + changed.join(", ") +
            ". Check GitHub independently before accepting in the userscript menu.");
    } catch {
        pendingHashes = null;
        reasons.push("Monitor files unavailable");
    }

    try {
        const r = await gmFetch(STATUS_URL, {"Accept": "application/vnd.github.raw+json"});
        const d = JSON.parse(r.responseText);
        const age = Date.now() - Date.parse(d.checked_at.replace(" ", "T").replace(" UTC", "Z"));
        if (!Number.isFinite(age) || age < -60000 || age > 600000) reasons.push("Verification stale");
        if (d.vercel_deploying) reasons.push("Deployment in progress");
        else if (d.deployment_ok === false && d.expected_commit && d.vercel_deployed_commit &&
                 d.expected_commit !== d.vercel_deployed_commit) reasons.push("Production commit mismatch");
        if (d.cron_fresh === false) reasons.push("Monitoring interrupted");
        if (d.review_ok !== true) reasons.push("Review unsuccessful or unavailable");
        if (d.ok !== true || d.cron_fresh !== true || d.deployment_ok !== true)
            reasons.push("Verification incomplete");
    } catch {
        reasons.push("Published status unavailable");
    }
    if (reasons.length) {
        if (isCooledDown(reasons.join("|"))) modal("TREAD — Pause sensitive uploads", reasons);
        return;
    }

    // 3. Tarkista security_model — hälytä jos muuttunut
    try {
        const r = await gmFetch("https://leima.io/version");
        const d = JSON.parse(r.responseText);
        const current = d.security_model;
        if (current) {
            const stored = GM_getValue("security_model", null);
            if (stored === null) {
                GM_setValue("security_model", current);
            } else if (stored !== current && isCooledDown("security_model_" + current)) {
                GM_setValue("security_model", current);
                modal("TREAD — Security model updated", [
                    "Leima's security model has changed: " + stored + " → " + current,
                    "Review what changed before submitting sensitive documents.",
                    "Check the release notes on GitHub.",
                ]);
            }
        }
    } catch { /* silent on network error */ }
}

main();
setInterval(main, 60 * 1000);
