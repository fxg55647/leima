"""
Upload the current sample to Arweave and prepare one log entry for push_status.py.

Run after tread_check.py. Exits 0 on success, 1 on failure — but tread.yml
marks this step continue-on-error so a failure never blocks the TREAD check itself.
"""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path

from irys_sdk import Builder
from irys_sdk.bundle.tags import from_dict as tags_from_dict

IRYS_PRIVATE_KEY = os.environ.get("IRYS_PRIVATE_KEY", "")
IRYS_NETWORK     = os.environ.get("IRYS_NETWORK", "mainnet")
IRYS_RPC_URL     = os.environ.get("IRYS_RPC_URL", "")
GATEWAY          = "https://devnet.irys.xyz" if IRYS_NETWORK == "devnet" else "https://gateway.irys.xyz"

status_path = Path("pages-output/status.json")
log_path    = Path("pages-output/status-log.jsonl")

status = json.loads(status_path.read_text())

# Attempt Arweave upload — always write log entry regardless of outcome
tx_id        = ""
arweave_error = ""

if not IRYS_PRIVATE_KEY:
    arweave_error = "IRYS_PRIVATE_KEY not set"
    print(arweave_error, file=sys.stderr)
else:
    try:
        builder = Builder("ethereum").wallet(IRYS_PRIVATE_KEY).network(IRYS_NETWORK)
        if IRYS_RPC_URL:
            builder = builder.rpc_url(IRYS_RPC_URL)
        uploader = builder.build()
        tags = tags_from_dict({
            "Content-Type":    "application/json",
            "App-Name":        "Leima",
            "Leima-Type":      "poide-status",
            "Checked-At":      status.get("checked_at", ""),
            "Deploy-Ok":       str(status.get("ok", False)).lower(),
        })
        result = uploader.upload(bytearray(status_path.read_bytes()), tags)
        tx_id  = result["id"]
        print(f"Uploaded: {GATEWAY}/{tx_id}")
    except Exception as e:
        arweave_error = str(e)
        print(f"Arweave upload failed: {e}", file=sys.stderr)

# push_status.py appends this entry to the exact branch revision it updates.
entry = {
    "ts":            status.get("checked_at", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")),
    "tx":            tx_id,
    "ok":            status.get("ok", False),
    "commit":        (status.get("vercel_deployed_commit") or "")[:7],
    "deploy_status":        status.get("deploy_status", ""),
    "deployment_ok":        status.get("deployment_ok", False),
    "deploying":            status.get("vercel_deploying", False),
    "review_conclusion":    status.get("review_conclusion"),
    "review_ok":            status.get("review_ok", False),
    "cron_fresh":           status.get("cron_fresh"),
    "disabled_workflows":   status.get("disabled_workflows", []),
    "actions_run_id":       status.get("actions_run_id", ""),
    "actions_run_url":      status.get("actions_run_url", ""),
    "error":                status.get("error", ""),
}
if arweave_error:
    entry["arweave_error"] = arweave_error

with log_path.open("w") as f:
    f.write(json.dumps(entry) + "\n")

if arweave_error:
    sys.exit(1)
