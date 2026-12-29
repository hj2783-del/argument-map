def find_standing(claims, removed):
    """Return the set of claim IDs that still stand.

    claims:  a dictionary like the ones in arguments.py
    removed: a set of claim IDs the user has rejected

    Rules:
    1. A removed claim does not stand.
    2. A premise (a claim with no supports) stands unless it was removed.
    3. A conclusion stands only if ALL of its supports stand.
    """
    standing = set()
    changed = True

    while changed:
        changed = False
        for claim_id, claim in claims.items():
            if claim_id in removed or claim_id in standing:
                continue
            if all(support in standing for support in claim["supports"]):
                standing.add(claim_id)
                changed = True

    return standing
