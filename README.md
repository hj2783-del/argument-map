# Argument map

Reject a premise and see which conclusions fall with it.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## How it works

An argument is stored as a set of claims, and each claim lists the claims that support it. A claim with no supports is a premise.

When you reject a premise, the program starts with the premises that are left. It then adds any conclusion whose supports are all still standing, and repeats until nothing new can be added. Conclusions that never get added have lost their support, so they turn red.

A red conclusion is not necessarily false. It only means that this argument no longer supports it.

## Examples

- **Mencius, the child at the well:** an argument that people are born with the beginnings of goodness.
- **A laptop theft claim:** an argument about whether an insurance claim should be paid.

## Next

Find the weakest premise: the one that brings down the most conclusions when it is rejected.

## Credits

Built by Hoseok Jeon. AI helped write the first version of the code and this README.
