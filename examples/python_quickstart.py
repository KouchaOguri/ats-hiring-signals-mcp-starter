"""Quickstart: Fetch Greenhouse, Lever & Ashby hiring signals via Apify."""

import json
import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    run_input = {
        "companies": ["discord", "zoox", "zapier"],
        "mode": "new_since_last_run",
        "outputType": "both",
        "includeDescription": False,  # Uses cheaper job-lite ($0.70/1k)
        "includeSalary": True,
        "maxJobsPerCompany": 50,
        "deltaStoreName": "my-revops-watchlist",
    }

    run = client.actor("hachimi/ats-hiring-signal-feed").call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    signals = [x for x in items if x.get("recordType") == "company_signal"]
    jobs = [x for x in items if x.get("recordType") == "job"]

    print(f"Signals: {len(signals)} | New jobs: {len(jobs)}")
    for sig in signals:
        print(
            f"- {sig['company']} ({sig['ats']}): {sig['openRoles']} open, "
            f"{sig['newLast7d']} in 7d, remote={sig['remoteShare']:.0%}, "
            f"median_salary={sig.get('medianSalaryByCurrency')}"
        )

    if jobs:
        print("\nFirst job record sample:")
        print(json.dumps(jobs[0], indent=2))


if __name__ == "__main__":
    main()
