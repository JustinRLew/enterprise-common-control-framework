"""A fictional bank asks about the same controls in several service boundaries."""
import csv
from pathlib import Path

# Customer questions are generated from the internal library to test scoping.
# Reuse is a proposal, never an assurance opinion.
SERVICES = {"Core":None, "Hosted":{"IAM","PAM","LOG","TPR","BCM","AUD"},
            "Assistant":{"IAM","NHI","AGT","AID","AIR","RAG"}}


def intake(rows):
    for service, domains in SERVICES.items():
        for c in rows:
            if domains and c["domain"] not in domains:
                continue
            uid=c["id"]
            status="Evidence needed"
            why="The implementation has no current workpaper."
            question=f'How do you {c["action"].lower()}?'
            if service!="Core":
                status="Scope review"
                why="Confirm this service uses the same operator, system and population before reusing evidence."
            elif c["outcome"]=="Supported":
                status="Review for release"
                why="Confirm test period and scope with Customer Trust before sharing."
            elif c["outcome"] in {"Failed","Design gap"}:
                status="Remediation"
                why=c["disposition"]
            elif c["outcome"]=="Incomplete":
                why=c["detail"]
            if service=="Assistant" and uid=="NHI-003":
                question="Do you review all assistant tool grants every month?"
                status="Commitment gap"
                why="The internal review is quarterly. Negotiate the term or implement a monthly review."
            yield [service+"-"+uid,service,question,uid,status,why]


def write_intake(rows,site):
    with (Path(site)/"bank.csv").open("w",newline="",encoding="utf8") as f:
        w=csv.writer(f)
        w.writerow(["request","service","question","candidate","status","reason"])
        w.writerows(intake(rows))
