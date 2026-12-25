"""Compile Meridian's catalog, replay the case, and publish only fictional records."""
import csv
from datetime import date
import json
from pathlib import Path
from intake import write_intake
import shutil
import uuid

ROOT = Path(__file__).resolve().parent


def records(path):
    for line in (ROOT / path).read_text(encoding="utf8").splitlines():
        if line and not line.startswith("#"):
            yield line.split("|")


def catalog():
    limits = {}
    for key, objective, owner, level, event, maximum, response in records("appetite.txt"):
        if key in limits:
            raise ValueError("Duplicate appetite")
        limits[key] = dict(objective=objective, risk_owner=owner, appetite=level,
                           metric=event, limit=int(maximum), breach_action=response)
    result = {}
    for row in records("controls.txt"):
        if row[0].startswith("@"):
            code, goal, operator, system, key, category, risk = row
            domain, index = code[1:], 0
            continue
        index += 1
        freq, action, evidence, test, *tags = row
        uid = f"{domain}-{index:03}"
        if uid in result or not all(row) or len(tags)>1:
            raise ValueError(uid)
        result[uid] = dict(id=uid, domain=domain, objective_group=goal,
                           risk_id="RSK-"+domain, risk=risk, appetite_id="RAS-"+key,
                           **limits[key], operator=operator, system=system, frequency=freq,
                           action=action, evidence=evidence, test=test, csf=category,
                           owasp=" ".join(tags), version="1.0",
                           procedure=f"Obtain {evidence.lower()} from {system}. {test}. "
                                     "Retain the extract, exceptions and reviewer sign-off.",
                           design="Pending", outcome="Untested", disposition="Schedule walkthrough")
    return result


def assess(data, stage="initial"):
    if stage not in ("initial","supplement","retest"):
        raise ValueError(stage)
    rows = catalog()
    day = date.fromisoformat(data["as_of"])
    population = set(data["inventory"])
    decisions = dict(data["quarterly_decisions"])
    receipts = set(data["removal_receipts"])
    if stage != "initial":
        decisions.update(data["supplement"])
    if stage == "retest":
        receipts.add("A03")
    if not population or decisions.keys()-population or set(decisions.values())-{"retain","remove"}:
        raise ValueError("Invalid review scope")
    missing = sorted(population-decisions.keys())
    outstanding = sorted(k for k,v in decisions.items() if v=="remove" and k not in receipts)
    waiver = data["waiver"]
    current = (waiver["resource"] in missing and waiver["owner"]==rows["IAM-004"]["operator"]
               and date.fromisoformat(waiver["expires"]) >= day)
    def record(uid, outcome, detail, action, design="Adequate"):
        rows[uid].update(design=design,outcome=outcome,detail=detail,disposition=action)
    status = "Failed" if outstanding else "Incomplete" if missing else "Supported"
    record("IAM-004",status,
           f"{len(decisions)} of {len(population)} decisions. Missing IDs: {', '.join(missing) or 'none'}. "
           f"Unverified removals: {', '.join(outstanding) or 'none'}. "
           + ("Waiver in scope. Keep the gap visible." if current else "No current waiver applies."),
           "Obtain removal confirmation." if outstanding else "Request contractor and agent decisions."
           if missing else "Retain the retest and sample next quarter.")
    invalid, absent = [], []
    for ticket, tenant, amount, actor, time in data["refunds"]:
        approval = data["approvals"].get(ticket)
        if not approval:
            absent.append(ticket)
        elif approval[:2] != [tenant,amount] or approval[2]==actor or approval[3]>=time:
            invalid.append(ticket)
    record("AGT-004","Failed" if invalid else "Incomplete" if absent or not data["refunds"] else "Supported",
           f"Invalid approvals: {', '.join(invalid) or 'none'}. Missing: {', '.join(absent) or 'none'}.",
           rows["AGT-004"]["breach_action"] if invalid else "Verify population and review traces.")
    provider = data["provider"]
    gap = date.fromisoformat(provider["through"]) < day and not provider["bridge"]
    record("TPR-002","Incomplete" if gap else "Supported",
           f"Provider coverage ends {provider['through']}. Bridge supplied: {provider['bridge']}.",
           "Obtain interim assurance for the uncovered period." if gap else "Verify report exceptions separately.")
    days = data["feed_days_missing"]
    if len(days)!=12 or any(type(n)!=int or n<0 or n>31 for n in days):
        raise ValueError("Expected twelve monthly counts")
    quarters = [sum(days[i:i+3]) for i in range(0,12,3)]
    over = quarters[-1]>rows["AUD-003"]["limit"]
    record("AUD-003","Failed" if over else "Supported",
           f"Days without current feeds by quarter: {quarters}. Q4 limit is 2.",
           rows["AUD-003"]["breach_action"] if over else "Continue weekly checks.")
    release = data["reviewed_release"]
    ok = set(release["required"]) <= set(release["completed"]) and bool(release["required"])
    record("SDLC-002","Supported" if ok else "Incomplete",
           "Recorded suites: "+", ".join(release["completed"]), "Confirm job outcomes before sign-off.")
    record("NHI-001","Design gap","The intake form accepts a team mailbox as the sole sponsor.",
           "Require an active person and verify against HR before activation.","Deficient")
    return list(rows.values())


def oscal(rows):
    """Export a minimal OSCAL catalog. No claim of federal authorization."""
    return {"catalog":{"uuid":str(uuid.uuid5(uuid.NAMESPACE_URL,"https://example.org/meridian/1.0")),
            "metadata":{"title":"Meridian AI controls","last-modified":"2026-12-31T00:00:00Z",
                        "version":"1.0","oscal-version":"1.1.2"},
            "controls":[{"id":c["id"].lower(),"title":c["action"],
                         "parts":[{"name":"statement","prose":f'{c["operator"]} / {c["frequency"]} / {c["action"]} in {c["system"]}.'}]}
                        for c in rows]}}


if __name__ == "__main__":
    site = ROOT/"site"
    site.mkdir(exist_ok=True)
    data = json.loads((ROOT/"evidence.json").read_text())
    initial = assess(data)
    write_intake(initial,site)
    versions = {s:next(c for c in assess(data,s) if c["id"]=="IAM-004")
                for s in ("initial","supplement","retest")}
    for name,obj in [("catalog",initial),("review",versions),("oscal",oscal(initial))]:
        (site/f"{name}.json").write_text(json.dumps(obj,indent=2))
    with (site/"controls.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=list(initial[0])+["detail"])
        writer.writeheader()
        writer.writerows(initial)
    for name in ("index.html","evidence.json","review.md"):
        shutil.copy(ROOT/name,site)
