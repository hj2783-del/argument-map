import streamlit as st

from arguments import ARGUMENTS
from logic import find_standing


def draw(claims, standing):
    """Describe the argument in DOT, a small language for drawing graphs."""
    lines = ["digraph {", "rankdir=BT", 'node [shape=box, style="rounded,filled"]']
    for claim_id, claim in claims.items():
        color = "#cdebd0" if claim_id in standing else "#f6c9c9"
        lines.append(f'{claim_id} [label="{claim_id}: {claim["text"]}", fillcolor="{color}"]')
        for support in claim["supports"]:
            lines.append(f"{support} -> {claim_id}")
    lines.append("}")
    return "\n".join(lines)


st.title("Argument map")
name = st.selectbox("Choose an argument", list(ARGUMENTS))
claims = ARGUMENTS[name]

st.write("Untick a premise to reject it, and see what falls with it.")
removed = set()
for claim_id, claim in claims.items():
    if not claim["supports"]:
        if not st.checkbox(claim["text"], value=True, key=f"{name}-{claim_id}"):
            removed.add(claim_id)

standing = find_standing(claims, removed)
st.graphviz_chart(draw(claims, standing))

fallen = [c["text"] for i, c in claims.items() if c["supports"] and i not in standing]
if fallen:
    st.error("No longer supported: " + "; ".join(fallen))
else:
    st.success("Every conclusion still stands.")
