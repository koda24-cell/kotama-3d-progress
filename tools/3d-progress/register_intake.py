"""Register a reviewed intake batch (intake/<batch>/batch.json) into the append-only registry.
Run only after the intake folder has passed the ClamAV scan in the same workflow job.
run_id / source_sha / updated_at come from the Actions run that performed the scan."""
import argparse, json, os, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from register import register

def run(registry, batch_dir, run_id, source_sha, now=None):
    batch = json.loads((batch_dir / "batch.json").read_text(encoding="utf-8"))
    stamp = now or datetime.now(timezone.utc).isoformat()
    changed = 0
    for item in batch["items"]:
        meta = {"id": item["id"], "name": item["name"], "floor": batch["floor"], "version": batch["version"],
                "status": batch["status"], "approval_state": batch.get("approval_state", "NOT_APPROVED"),
                "publication_cleared": batch.get("publication_cleared") is True, "kind": "render",
                "run_id": run_id, "source_sha": source_sha, "updated_at": stamp, "images": item["images"]}
        if register(registry, meta, batch_dir / item["id"]): changed += 1
    return changed, len(batch["items"])

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--registry", type=Path, required=True); p.add_argument("--batch", type=Path, required=True)
    a = p.parse_args()
    rid = int(os.environ["GITHUB_RUN_ID"]); sha = os.environ["GITHUB_SHA"]
    c, n = run(a.registry, a.batch, rid, sha)
    print(f"registered {c}/{n}")
