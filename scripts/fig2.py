# Chi-square test and stacked bar plot for mistake types by agent


import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency


GROUPS = {
    "Functional / Logic Bug": "Broken code",
    "Type / API Misuse": "Broken code",
    "Incomplete Implementation": "Broken code",
    "Incorrect Approach": "Wrong choices",
    "Unnecessary Changes": "Wrong choices",
    "Documentation Error": "Wrong choices",
    "Missing Test / Error Handling": "Gaps & other",
    "Race condition": "Gaps & other",
    "Naming mismatch": "Gaps & other",
}

ORDER = ["Broken code", "Wrong choices", "Gaps & other"]
COLORS = ["#1f2a5c", "#4a5fad", "#9ba8d8"]

df = pd.read_csv("data/labelled_pull_requests.csv")
df["group"] = df["mistake_type"].map(GROUPS)
df = df[df["group"].notna()]

table = pd.crosstab(df["agent"], df["group"])[ORDER]
print(table, "\n")

chi2, p, dof, expected = chi2_contingency(table)
print(f"chi2 = {chi2}, dof = {dof}, p = {p}")

# Plot in desending order 
table = table.iloc[::-1]
percents = table.div(table.sum(axis=1), axis=0) * 100

ax = percents.plot(kind="barh", stacked=True, color=COLORS, width=0.8, figsize=(3.1, 2.0), edgecolor="black", linewidth=0.6)

# Setting percentages on the bars
for i, container in enumerate(ax.containers):
    ax.bar_label(container, fmt="%.0f%%", label_type="center", fontsize=7, fontweight="bold",
                 color="white" if i < 2 else "black")


ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.22), ncol=3, frameon=False)
ax.set_xlim(0, 100)
ax.set_xlabel("Share of each agent's mistakes")
plt.savefig("figures/fig2.pdf", bbox_inches="tight")