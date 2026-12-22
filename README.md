# LFP BESS Lifecycle Recovery Analyzer

## 1. Project Overview

This project presents a Python-based tool to estimate the end-of-life material recovery potential of an illustrative Lithium Iron Phosphate (LFP) Battery Energy Storage System (BESS).

Inspired by a utility-scale LFP battery storage architecture, this project extends an earlier 2.56 kWh battery recycling assessment to an illustrative 1.286 MWh energy storage system.

The tool automates material recovery calculations, evaluates different recovery scenarios and visualizes the results through an interactive Streamlit dashboard.

## 2. Project Objectives

- Scale battery material inventory from a reference LFP battery to a larger BESS.
- Estimate material recovery and remaining material quantities.
- Compare Low, Base and High recovery scenarios.
- Evaluate recycling efficiency using two accounting approaches.
- Compare selected results with EU battery recycling and material recovery targets.
- Generate a simplified Digital Battery Passport-style JSON output.

## 3. Battery System Configuration

The illustrative system uses the following configuration:

| Parameter | Value |
|---|---:|
| Battery chemistry | LFP |
| Cell voltage | 3.2 V |
| Cell capacity | 314 Ah |
| Cells per module | 16 |
| Modules per rack | 8 |
| Number of racks | 10 |
| Total nominal energy | 1.286 MWh |

The material inventory is scaled from a 2.56 kWh reference battery using an energy-based scaling assumption.

## 4. Methodology

### Material Recovery

Recovered material mass is calculated as:

Recovered Mass = Initial Material Mass × Recovery Rate

Remaining material is estimated by subtracting recovered mass from initial material mass.

### Sensitivity Analysis

Three scenarios are evaluated:

- Low: 90% of base recovery rates.
- Base: Selected literature-based recovery rates.
- High: 110% of base recovery rates.

The Low and High scenarios represent assumed relative variations of ±10%.

### Recycling Efficiency

Two accounting approaches are considered:

- Case A: Includes additional optional cell-level elements.
- Case B: Excludes these additional elements.

### Digital Battery Passport

A simplified JSON output contains battery chemistry, energy capacity, configuration, material inventory, recovery scenario and assessment assumptions.

## 5. Technologies Used

- Python
- Pandas
- Plotly
- Streamlit
- JSON

## 6. Project Files

- `app.py` – Interactive Streamlit dashboard.
- `calc.py` – Battery scaling and recovery calculations.
- `materials.csv` – Material inventory and recovery assumptions.
- `README.md` – Project documentation.
- `requirements.txt` – Python dependencies.

## 7. How to Run

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## 8. Assumptions and Limitations

1. Material quantities are scaled linearly from a 2.56 kWh reference battery to an illustrative 1.286 MWh BESS.
2. Rack, cooling, enclosure and container hardware are excluded from the material inventory.
3. Recovery rates are based on selected literature values and assumptions, not measured industrial recycling data.
4. Low and High scenarios represent assumed relative variations of ±10% from base recovery rates.
5. Copper recovery represents physical separation only.
6. Fluorine recovery represents precipitation-stage efficiency, not necessarily overall battery recovery.
7. Aluminium recovery streams are assumed to be separate and non-overlapping.
8. Phosphorus and oxygen recovery values are inferred from iron recovery assumptions.
9. The material inventory is not a complete characterization of the battery.
10. Regulatory comparisons are illustrative and do not establish regulatory compliance.
11. The JSON passport is a simplified prototype, not an official EU-compliant Digital Battery Passport.

## 9. Disclaimer

This project is an independent technical learning exercise exploring the connection between battery system architecture, end-of-life material recovery and product lifecycle information.

Results are illustrative and should not be interpreted as verified industrial recycling performance or regulatory compliance.

## 10. Author

**Shivani Bagul**

M.Tech, Chemical Engineering  
Indian Institute of Technology Madras