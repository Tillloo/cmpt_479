# Bar graph of how often each mistake type appears in data/labelled_pull_requests.csv


import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.figsize": (3.5, 2.8), "font.size": 8, "pdf.fonttype": 42, "text.color": "black",
                     "font.family": "serif", "font.serif": ["Times New Roman", "STIXGeneral"],
                     "mathtext.fontset": "stix"})

df = pd.read_csv("data/labelled_pull_requests.csv")
counts = df["mistake_type"].value_counts(ascending=True)
counts = counts.drop("mistake_type", errors="ignore")
percents = counts / counts.sum() * 100

ax = counts.plot(kind="barh", width=0.8, edgecolor="black", linewidth=0.6)
ax.bar_label(ax.containers[0], labels=[f"{p:.1f}%" for p in percents], padding=3)
plt.title("Mistake Type Frequency")
plt.xlabel("Number of Comments")
plt.ylabel("")
plt.margins(x=0.32)
plt.tight_layout()
plt.savefig("figures/mistake_frequency.pdf")
plt.show()
