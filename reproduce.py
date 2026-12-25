"""Machine downtime per factory from the Daikibo telemetry file. Each reading covers 10 minutes."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

rows = json.load(open("daikibo-telemetry-data.json", encoding="utf-8"))
df = pd.DataFrame({"factory": r["location"]["factory"].replace("daikibo-", ""), "device": r["deviceType"], "bad": r["data"]["status"] != "healthy"} for r in rows)
by_factory = (df.groupby("factory")["bad"].sum() * 10 / 60).sort_values(ascending=False)
worst = by_factory.index[0]
by_device = (df[df.factory == worst].groupby("device")["bad"].sum() * 10 / 60).sort_values(ascending=False)

print(f"Readings: {len(df):,}\n\nDowntime in hours, by factory")
print(by_factory.round(1).to_string(header=False))
print(f"\nDowntime in hours at {worst}, by machine type")
print(by_device[by_device > 0].round(1).to_string(header=False))

os.makedirs("outputs", exist_ok=True)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.6))
by_factory[::-1].plot.barh(ax=ax[0], color="#2a78a8", title="Downtime by factory (hours)", ylabel="")
by_device[by_device > 0][::-1].plot.barh(ax=ax[1], color="#c8702a", title=f"Downtime at {worst} (hours)", ylabel="")
plt.tight_layout()
plt.savefig("outputs/downtime.png", dpi=110)
