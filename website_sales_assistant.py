"""Qualify an enquiry using the seller's own criteria."""
from __future__ import annotations

FIELDS = ("service", "budget", "timeline")

def qualify(message: str, criteria: dict) -> dict:
    found: dict[str, object] = {}
    for line in message.splitlines():
        if ":" not in line:
            continue
        key, value = [part.strip() for part in line.split(":", 1)]
        key = key.lower()
        if key == "budget":
            found[key] = int(value)
        elif key == "timeline":
            found[key] = int(value)
        elif key == "service":
            found[key] = value.lower()
    missing = [field for field in FIELDS if field not in found]
    if missing:
        return {"status": "needs_info", "missing": missing, "question": "Please share " + ", ".join(missing) + "."}
    service = str(found["service"])
    if service not in [item.lower() for item in criteria.get("services", [])]:
        return {"status": "unqualified", "reason": "service"}
    if int(found["budget"]) < criteria["min_budget"]:
        return {"status": "unqualified", "reason": "budget"}
    if int(found["timeline"]) > criteria["max_weeks"]:
        return {"status": "nurture", "reason": "timeline"}
    return {"status": "qualified", "brief": {"service": service, "budget": found["budget"], "timeline": found["timeline"]}}

def main() -> None:
    print(qualify("service: website\nbudget: 5000\ntimeline: 6", {"services": ["website"], "min_budget": 2000, "max_weeks": 12})["status"])

if __name__ == "__main__":
    main()
