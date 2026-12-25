# Architecture: Daikibo Machine Downtime

## Overview

A manufacturer has four factories and thousands of sensor messages, but no clear answer about where production stops. Finds which factory and machine stop most often.

## Diagram

```mermaid
flowchart LR
  n0["Telemetry<br/><small>160,704 readings</small>"]
  n1["Downtime<br/><small>10 minutes per bad reading</small>"]
  n2["Tableau dashboard<br/><small>Book1.twb</small>"]
  n3["Python check<br/><small>reproduce.py</small>"]
  n4["Answer<br/><small>Factory and machine</small>"]
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n2 --> n4
  n3 --> n4
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Telemetry | `daikibo-telemetry-data.json` | One month of readings |
| Dashboard | `Book1.twb` | Tableau workbook |
| Check | `reproduce.py` | Same numbers in Python |
| Equality task | `Equality Table - Classified BY SREE CHAKRA REDDY.xlsx` | Pay equality classes |

## Data flow

1. Load the telemetry
2. Mark unhealthy readings
3. Add up ten minutes for each
4. Compare factories, then machine types

## Key design decisions

- Simple counting is enough for a clear answer

## Limitations and current status

**Status:** Completed - results reproduced

- Virtual job simulation, not employment at the company
- One month of data
- Every machine has 4,464 readings but only 144 different times (each time appears 31 times), so the data allows no statement about single days. The totals per factory are not affected
