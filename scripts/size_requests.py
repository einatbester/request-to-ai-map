"""Turn a request inventory CSV into a Markdown workload and roadmap report."""

import argparse
import csv
import html
import re
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path


AI_END_TO_END_MIN_HOURS = 20
FIRST_VERSION_LIMIT = 3
KEEP_WITH_PEOPLE = "keep with people"

LEVELS = {"low", "medium", "high"}
YES_NO = {"yes", "no"}
COLUMNS = {
    "request_type", "monthly_volume", "avg_minutes", "rule_based",
    "needs_judgement", "risk_if_wrong", "self_service_possible",
}


@dataclass
class Request:
    name: str
    hours: Decimal
    minutes: Decimal
    risk: str
    recommendation: str
    reason: str


def recommend(rule_based, needs_judgement, risk, self_service, hours):
    if risk == "high":
        return KEEP_WITH_PEOPLE, "A mistake would have serious consequences."
    if risk == "low" and not needs_judgement and self_service:
        return "move to self-service", "Requesters can complete this low-risk task directly."
    if risk == "low" and not needs_judgement and rule_based == "high":
        if hours >= AI_END_TO_END_MIN_HOURS:
            return "AI end to end", "Clear rules, low risk, and enough work to justify setup."
        return (
            "AI drafts, human approves",
            "The rules are clear, but the workload is below the minimum for full automation.",
        )
    if rule_based in {"high", "medium"}:
        return "AI drafts, human approves", "AI can prepare a draft and a person can check it."
    return KEEP_WITH_PEOPLE, "There are too few clear rules for a reliable AI draft."


def read_requests(csv_path):
    requests = []
    with csv_path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        if set(headers) != COLUMNS or len(headers) != len(COLUMNS):
            raise ValueError("CSV must contain exactly these columns - " + ", ".join(sorted(COLUMNS)))

        for row in reader:
            try:
                if None in row or None in row.values():
                    raise ValueError("each row must contain one value per column")
                name = row["request_type"].strip()
                if not name:
                    raise ValueError("request_type is required")
                volume = int(row["monthly_volume"])
                minutes = Decimal(row["avg_minutes"])
                if volume < 0 or not minutes.is_finite() or minutes < 0:
                    raise ValueError("volume and average minutes must be non-negative and finite")
                rules = row["rule_based"].strip().lower()
                risk = row["risk_if_wrong"].strip().lower()
                judgement = row["needs_judgement"].strip().lower()
                self_service = row["self_service_possible"].strip().lower()
                if rules not in LEVELS or risk not in LEVELS:
                    raise ValueError("rule_based and risk_if_wrong must be low, medium, or high")
                if judgement not in YES_NO or self_service not in YES_NO:
                    raise ValueError("needs_judgement and self_service_possible must be yes or no")
                hours = volume * minutes / 60
                recommendation, reason = recommend(
                    rules, judgement == "yes", risk, self_service == "yes", hours
                )
            except (ArithmeticError, ValueError) as error:
                raise ValueError(f"CSV line {reader.line_num} - {error}") from error
            requests.append(Request(name, hours, minutes, risk, recommendation, reason))

    if not requests:
        raise ValueError("CSV must contain at least one request type")
    return sorted(requests, key=lambda request: request.hours, reverse=True)


def markdown_name(name):
    single_line = " ".join(name.splitlines())
    return re.sub(r"([\\|`*_[\]~!])", r"\\\1", html.escape(single_line, quote=False))


def render_report(requests):
    first = [
        index for index, request in enumerate(requests)
        if request.risk == "low" and request.hours > 0
        and request.recommendation != KEEP_WITH_PEOPLE
    ][:FIRST_VERSION_LIMIT]

    lines = [
        "# Request to AI map", "",
        "The numbers come from `scripts/size_requests.py`.", "",
        "| Request type | Baseline hours per month | Baseline minutes per request | Risk | Recommendation | Reason |",
        "| --- | ---: | ---: | --- | --- | --- |",
    ]
    for request in requests:
        lines.append(
            f"| {markdown_name(request.name)} | {request.hours:.2f} | {request.minutes:f} "
            f"| {request.risk} | {request.recommendation} | {request.reason} |"
        )

    lines.extend(["", "## Roadmap", "", "### First version", ""])
    lines.append("Start with the largest low-risk workloads that have a change to pilot.")
    lines.append("")
    lines.extend(
        f"- {markdown_name(requests[index].name)} - {requests[index].recommendation}"
        for index in first
    )
    if not first:
        lines.append("No low-risk changes to pilot.")

    lines.extend(["", "### Later changes", ""])
    later = [
        f"- {markdown_name(request.name)} - {request.recommendation}"
        for index, request in enumerate(requests)
        if index not in first and request.recommendation != KEEP_WITH_PEOPLE
    ]
    lines.extend(later or ["No later changes."])

    lines.extend(["", "### No change planned", ""])
    no_change = [
        f"- {markdown_name(request.name)}" for request in requests
        if request.recommendation == KEEP_WITH_PEOPLE
    ]
    lines.extend(no_change or ["No request types in this group."])

    lines.extend([
        "", "## What to track", "",
        "For each request type, use the table as the before baseline. After any change,",
        "measure average staff handling minutes per request and total staff hours per month.",
        "Include staff time spent reviewing drafts and handling exceptions. Compare both",
        "measures with the baseline and record monthly volume so changes in demand are visible.",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="Path to the request inventory CSV")
    args = parser.parse_args()
    try:
        report = render_report(read_requests(args.csv_path))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Could not read the request inventory - {error}\n")
    print(report)


if __name__ == "__main__":
    main()
