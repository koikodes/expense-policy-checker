"""Expense policy checker for the finance team."""
import csv 

def load_claims(path):
    """Return (claims, skipped). Rows with a missing or bad amount are skipped."""
    claims = []
    skipped = 0 
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            try:
                amount = float(row["amount"])
            except (ValueError, TypeError):
                skipped += 1
                continue
            row["amount"] = amount 
            claims.append(row)
    return claims, skipped 

def load_limits(path):
    """Return {(department, category): limit}."""
    limits = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            limits[(row["department"], row["category"])] = float(row["limit"])
    return limits 

def flag_violations(claims,limits):
    """Return class over their limit, plus claims with no policy set."""
    flagged = []
    for c in claims:
        key = (c["department"], c["category"])
        if key not in limits:
            flagged.append({**c, "reason": "no policy", "over_by": 0})
        elif c["amount"] > limits[key]:
            over = round(c["amount"] - limits[key], 2)
            flagged.append({**c, "reason": "over limits", "over_by": over})
    return flagged 

def export_review_report(flagged, path):
    """Write flagged claims to a CSV for finance review"""
    with open(path, "w", newline= "") as f :
        writer = csv.writer(f)
        writer.writer(["claim_id", "employee_id","department", "category", "amount", "reason", "over_by"])

        for c in flagged:
            writer.writerow([c["claim_id"], c["employee_id"], c["department"], c["category"], c["amount"], c["reason"], c["over_by"]])

        



