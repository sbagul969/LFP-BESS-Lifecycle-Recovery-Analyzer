import pandas as pd

SCALE = 3.2 * 314 / 1000 * 16 * 8 * 10 / 2.56   # container kWh / reference kWh
SCENARIOS = {"Low": 0.9, "Base": 1.0, "High": 1.1}  # our +/-10% assumption

def run(factor):
    d = pd.read_csv("materials.csv")
    d["recovery"] = (d["recovery"] * factor).clip(upper=1)  # never above 100%
    d["recovered_kg"] = d["input_kg"] * d["recovery"]
    return d

def efficiency(d, include_optional):
    if not include_optional:
        d = d[d["optional"] == 0]
    return d["recovered_kg"].sum() / d["input_kg"].sum()

if __name__ == "__main__":
    for name, factor in SCENARIOS.items():
        d = run(factor)
        print(f"{name:5s} Case A {efficiency(d, True):.1%}  "
              f"Case B {efficiency(d, False):.1%}  "
              f"Recovered {d['recovered_kg'].sum() * SCALE / 1000:.2f} t")
