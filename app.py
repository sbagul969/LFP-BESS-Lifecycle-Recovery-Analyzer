import json
import pandas as pd
import plotly.express as px
import streamlit as st
from calc import run, efficiency, SCALE, SCENARIOS

st.set_page_config(page_title="LFP Container End-of-Life", page_icon="🔋", layout="wide")
st.title("🔋 LFP Container: End-of-Life View")
st.caption("Scaled from a 2.56 kWh reference battery. Illustrative estimate, not a compliance result.")

name = st.sidebar.radio("Recovery scenario", list(SCENARIOS), index=1)
st.sidebar.caption("Low and High are our ±10% assumption.")
optional = st.sidebar.toggle("Count optional elements (Case A)", value=True)

d = run(SCENARIOS[name])
d["Recovered (t)"] = d["input_kg"] * d["recovery"] * SCALE / 1000
d["Not recovered (t)"] = d["input_kg"] * SCALE / 1000 - d["Recovered (t)"]
re = efficiency(d, optional)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Container energy", f"{2.56 * SCALE / 1000:.2f} MWh")
c2.metric("Battery mass", f"{d['input_kg'].sum() * SCALE / 1000:.2f} t")
c3.metric("Recovered (all materials)", f"{d['Recovered (t)'].sum():.2f} t")
c4.metric("Recycling efficiency", f"{re:.1%}")

tab1, tab2, tab3 = st.tabs(["Recovery", "Compliance", "Passport"])

with tab1:
    fig = px.bar(d, y="material", x=["Recovered (t)", "Not recovered (t)"],
                 orientation="h", color_discrete_sequence=["#1D9E75", "#D3D1C7"])
    fig.update_layout(yaxis={"categoryorder": "total ascending", "title": ""},
                      xaxis_title="tonnes", legend_title="")
    st.plotly_chart(fig)

with tab2:
    st.subheader("Recycling efficiency (lithium batteries)")
    used = d if optional else d[d["optional"] == 0]
    rows = []
    for year, target in [("End 2025", 0.65), ("End 2030", 0.70)]:
        gap = max(0, target * used["input_kg"].sum() - used["recovered_kg"].sum())
        rows.append([year, f"{target:.0%}", f"{re:.1%}",
                     "Meets" if re >= target else "Below",
                     f"{gap * SCALE / 1000:.2f} t"])
    st.table(pd.DataFrame(rows, columns=["By", "Target", "Result", "Status", "Extra recovery needed"]))

    if optional:
        main = d[d["material"].isin(["Graphite", "Iron", "Phosphorus", "Oxygen"])]
        st.info(f"Graphite and FePO4 still unrecovered: {main['Not recovered (t)'].sum():.2f} t. "
                "Compare this with the extra recovery needed.")

    st.subheader("Material recovery")
    rows = []
    for mat, t27, t31 in [("Lithium", 0.50, 0.80), ("Copper", 0.90, 0.95)]:
        r = d.loc[d["material"] == mat, "recovery"].iloc[0]
        rows.append([mat, f"{r:.1%}",
                     f"{t27:.0%}: {'Meets' if r >= t27 else 'Below'}",
                     f"{t31:.0%}: {'Meets' if r >= t31 else 'Below'}"])
    st.table(pd.DataFrame(rows, columns=["Material", "Recovery", "End 2027", "End 2031"]))
    st.caption("Copper counts physical separation only.")

with tab3:
    st.caption("A simplified passport-style summary, not the official EU format.")
    passport = {
        "product": "LFP storage container (illustrative)",
        "chemistry": "LiFePO4 / graphite",
        "energy_MWh": round(2.56 * SCALE / 1000, 2),
        "configuration": "16 cells per module, 8 modules per rack, 10 racks",
        "battery_mass_t": round(d["input_kg"].sum() * SCALE / 1000, 2),
        "materials_t": {m: round(k * SCALE / 1000, 3) for m, k in zip(d["material"], d["input_kg"])},
        "scenario": name,
        "recycling_efficiency_pct": round(re * 100, 1),
        "assumptions": [
            "Mass scales linearly with energy",
            "Excludes rack, cooling and container hardware",
            "Recovery rates come from different studies",
            "Phosphorus and oxygen recovery inferred from iron",
        ],
    }
    st.json(passport)
    st.download_button("Download passport (JSON)", json.dumps(passport, indent=2), "passport.json")
