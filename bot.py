"""
Bounty Verifier Bot — Automates verification of RustChain bounty submissions.

Checks:
1. PR is merged
2. Wallet address is valid
3. Issue has the correct labels
"""

import json
import os
import requests

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
WALLET_PREFIX = "RTC"

def verify_pr(owner: str, repo: str, pr_number: int) -> dict:
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    resp = requests.get(url, headers=headers)
    data = resp.json()

    merged = data.get("merged", False)
    labels = [l["name"] for l in data.get("labels", [])]

    return {
        "pr": pr_number,
        "merged": merged,
        "labels": labels,
        "has_bounty_label": "bounty" in labels,
        "valid": merged and ("bounty" in labels),
    }

def check_wallet(address: str) -> bool:
    return address.startswith(WALLET_PREFIX) and len(address) > 10


if __name__ == "__main__":
    result = verify_pr("Scottcjn", "RustChain", 8018)
    print(json.dumps(result, indent=2))
