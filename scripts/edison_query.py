#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["edison-client"]
# ///

import argparse
import json
import os
import sys

from edison_client import EdisonClient, TaskRequest, JobNames


def main():
    parser = argparse.ArgumentParser(description="Run an Edison research query")
    parser.add_argument(
        "--job",
        required=True,
        choices=["LITERATURE", "PRECEDENT", "MOLECULES", "ANALYSIS"],
    )
    parser.add_argument("--query", required=True)
    parser.add_argument("--continue-from", metavar="TASK_ID")
    args = parser.parse_args()

    api_key = os.environ.get("EDISON_PLATFORM_API_KEY")
    if not api_key:
        print(json.dumps({"error": "EDISON_PLATFORM_API_KEY not set"}))
        sys.exit(1)

    client = EdisonClient(api_key=api_key, cleanup_on_exit=False)

    runtime_config = (
        {"continued_job": {"task_id": args.continue_from}}
        if args.continue_from
        else None
    )
    request = TaskRequest(
        name=getattr(JobNames, args.job),
        query=args.query,
        runtime_config=runtime_config,
    )

    results = client.run_tasks_until_done(request)
    result = results[0]

    get = lambda obj, k: obj.get(k) if isinstance(obj, dict) else getattr(obj, k, None)
    output = {
        "task_id": str(get(result, "task_id") or get(result, "id") or ""),
        "formatted_answer": get(result, "formatted_answer"),
        "answer": get(result, "answer"),
        "has_successful_answer": get(result, "has_successful_answer"),
    }
    print(json.dumps(output, indent=2, default=str))
    sys.exit(0 if output.get("has_successful_answer") else 1)


if __name__ == "__main__":
    main()
