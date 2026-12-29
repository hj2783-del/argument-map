from logic import find_standing

claims = {
    # C2 is listed before C1 on purpose: order should not matter.
    "C2": {"text": "", "supports": ["C1", "P3"]},
    "C1": {"text": "", "supports": ["P1", "P2"]},
    "P1": {"text": "", "supports": []},
    "P2": {"text": "", "supports": []},
    "P3": {"text": "", "supports": []},
}

assert find_standing(claims, set()) == {"P1", "P2", "P3", "C1", "C2"}
assert find_standing(claims, {"P3"}) == {"P1", "P2", "C1"}
assert find_standing(claims, {"P1"}) == {"P2", "P3"}
assert find_standing(claims, {"C1"}) == {"P1", "P2", "P3"}
print("All tests passed")
