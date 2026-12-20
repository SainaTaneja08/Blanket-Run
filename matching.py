
def match_donations(donations, requests):
    """Match available supplies with shelter requests."""

    urgency_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    # Work with copies so the original data is not changed.
    available = [
        {
            "donor": d["donor"],
            "item": d["item"],
            "quantity": int(d["quantity"]),
            "location": d["location"]
        }
        for d in donations
    ]

    sorted_requests = sorted(
        requests,
        key=lambda r: urgency_order.get(r["urgency"], 4)
    )

    matches = []

    for request in sorted_requests:
        needed = int(request["quantity"])

        for donation in available:
            if needed <= 0:
                break

            if donation["item"] == request["item"] and donation["quantity"] > 0:
                allocated = min(needed, donation["quantity"])

                matches.append({
                    "shelter": request["shelter"],
                    "donor": donation["donor"],
                    "item": request["item"],
                    "quantity": allocated,
                    "urgency": request["urgency"],
                    "shelter_location": request["location"],
                    "donation_location": donation["location"]
                })

                donation["quantity"] -= allocated
                needed -= allocated

    return matches
