# Daikibo Machine Downtime

Finds which factory and machine stop most often.

<!-- demo:start -->
[![Watch the demo of Daikibo Machine Downtime](./demo-thumbnail.jpg)](https://drive.google.com/file/d/1iyZm9KM9w8qjFkw_qNT09O2x40_qD5NO/view)

**[Watch the video on Google Drive](https://drive.google.com/file/d/1iyZm9KM9w8qjFkw_qNT09O2x40_qD5NO/view)** (3:07, AI voice) · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - results reproduced
<!-- demo:end -->

## The problem

A manufacturer has four factories and thousands of sensor messages, but no clear answer about where production stops.

## What it does

- Telemetry from four factories
- Downtime by factory and machine
- Tableau dashboard
- Pay equality table in Excel

## How it works

```mermaid
flowchart LR
    n00["Telemetry<br/>160,704 readings"]
    n10["Downtime<br/>10 minutes per bad reading"]
    n20["Tableau dashboard<br/>Book1.twb"]
    n21["Python check<br/>reproduce.py"]
    n30["Answer<br/>Factory and machine"]
    n00 --> n10
    n10 --> n20
    n10 --> n21
    n20 --> n30
    n21 --> n30
```

## Components

| Part | Where | What it does |
|---|---|---|
| Dashboard | `Book1.twb` | Tableau workbook |
| Check | `reproduce.py` | Same numbers in Python |
| Equality task | `Equality Table - Classified BY SREE CHAKRA REDDY.xlsx` | Pay equality classes |

## Design decisions

- Simple counting is enough for a clear answer

## Run it

```
pip install pandas matplotlib
python reproduce.py
Open Book1.twb in Tableau
```

## Built with

Tableau, Excel, Python, pandas

## Known limits

- Virtual job simulation, not employment at the company
- One month of data

## Not in this repository

- `daikibo-telemetry-data.json`: the data file from the Deloitte virtual job simulation
- The model answer, which is not mine to share
