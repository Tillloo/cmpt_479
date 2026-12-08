# Test if lines added/deleted differ between the mistake groups

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import kruskal

plt.rcParams.update({"font.size": 9})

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

df = pd.read_csv("data/labelled_pull_requests_with_size.csv")
df["group"] = df["mistake_type"].map(GROUPS)
df = df[df["group"].notna() & df["additions"].notna()]
print(df.groupby("group")[["additions", "deletions"]].agg(["count", "median"]))

fig, axes = plt.subplots(1, 2, figsize=(3.5, 2.4), sharey=True)
for ax, column, title in zip(axes, ["additions", "deletions"], ["Lines added", "Lines deleted"]):
    groups = [df.loc[df["group"] == g, column] for g in ORDER]
    p = kruskal(*groups).pvalue
    print(f"{column}: Kruskal-Wallis p = {p:.3f}")

    box = ax.boxplot(groups, patch_artist=True, widths=0.6, medianprops={"color": "white"})
    for patch, color in zip(box["boxes"], COLORS):
        patch.set_facecolor(color)
    ax.set_yscale("symlog")
    ax.set_title(f"{title} (p = {p:.3f})")

axes[0].set_ylabel("Lines (log scale)")
plt.tight_layout()
fig.legend(box["boxes"], ORDER, loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=3)
plt.savefig("figures/fig3.pdf", bbox_inches="tight")
