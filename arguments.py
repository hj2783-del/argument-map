# Each claim has an ID, some text, and the IDs of the claims that support it.
# A claim with no supports is a premise: we assume it unless it is removed.

ARGUMENTS = {
    "Mencius: the child at the well": {
        "P1": {"text": "Anyone who sees a child about to fall into a well feels alarm", "supports": []},
        "P2": {"text": "That alarm comes before any thought of reward", "supports": []},
        "P3": {"text": "Compassion is the beginning of goodness", "supports": []},
        "C1": {"text": "Compassion is natural, not learned", "supports": ["P1", "P2"]},
        "C2": {"text": "People are born with the beginnings of goodness", "supports": ["C1", "P3"]},
    },
    "Insurance: a laptop theft claim": {
        "P1": {"text": "The policy was active on the day of the theft", "supports": []},
        "P2": {"text": "The policy covers theft", "supports": []},
        "P3": {"text": "The theft was reported on time", "supports": []},
        "C1": {"text": "The theft is covered", "supports": ["P1", "P2"]},
        "C2": {"text": "The claim should be paid", "supports": ["C1", "P3"]},
    },
}
