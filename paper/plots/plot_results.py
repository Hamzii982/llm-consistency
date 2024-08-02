import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import rc

rc('text', usetex=True)
rc('text.latex', preamble=r'\usepackage{amssymb} \usepackage{amsmath} \usepackage{bm} \usepackage{sansmath} \sansmath')
sns.set_style("ticks")
# rc.rcParams.update(rc.rcParamsDefault)
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    'figure.autolayout': True,
    "font.sans-serif": ["Times"]})

# Sample Data: Replace these with actual results
categories = [r'$\text{P}_{\checkmark}$', r'$\text{P}_{=}$', r'$\text{P}$', r'$\text{PV}$']

# Generate random data for demonstration (replace with actual data)
technique_A_final = [
    [40, 68, 40.8, 68, 88],
    [64, 68, 64, 68, 63.67],
    [58.4],
    [49]
]
technique_B_final = [
    [77.6, 89.6, 78.4, 88.8, 88.8],  # Metric 1 (All Configs)
    [59, 61, 59, 61, 56.33],  # Metric 2 (All Configs)
    [99.2],                        # Metric 3 (Only Config 5)
    [99]                        # Metric 4 (Only Config 5)
]

# Second subplot: 2 metrics applicable to all configurations and techniques
categories_2 = [r'$\text{F}_{\checkmark}$', r'$\text{F}_{=}$']
technique_A_2 = [
    [8, 3.2, 16.8, 3.2, 0.8],
    [9, 2, 8, 5, 4.17]
]
technique_B_2 = [
    [6.4, 6.4, 28, 24, 26.4],
    [3, 3, 3, 2, 9]
]

# Third subplot: 1 metric with 5 pairs of stacked bars
categories_3 = [r'$\bar{\mathrm{d}}$']
technique_A_3_full = [36.16, 70.51, 36.16, 70.51, 63.47]
technique_B_3_full = [112.14, 114.06, 112.14, 114.06, 94.42]
errors_A_full = [14.16, 12.13, 14.16, 12.13, 13.65]
errors_B_full = [21.5, 20.29, 21.5, 20.29, 14.07]

hatches = ['/', '', '/', '', '/', '', '/', '', '/', '']

# Adjust bar width and x-axis positions
bar_width = 0.15
index = np.array([0, 1, 1.66, 2])
index_2 = np.arange(len(categories_2))
bar_width_3 = 0.3
index_3_full = np.arange(len(categories_3))

# Set up the grid with different widths for the subplots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5), gridspec_kw={'width_ratios': [3, 2, 1]})

# Plot 1: Overlapping bars for original plot with 3rd and 4th metrics closer
for i, (technique_a, technique_b) in enumerate(zip(technique_A_final, technique_B_final)):
    if len(technique_a) > 1:
        for j in range(len(technique_a)):
            ax1.bar(index[i] + (j - 2) * bar_width, technique_B_final[i][j], bar_width, color=plt.get_cmap('tab20')(2*j + 1), label=f'C{j+1} - GPT-4' if i == 0 else "", edgecolor='black', hatch=hatches[2*j + 1])
            ax1.bar(index[i] + (j - 2) * bar_width, technique_A_final[i][j], bar_width * 0.6, color=plt.get_cmap('tab20')(2*j), label=f'C{j+1} - GPT-3.5' if i == 0 else "", edgecolor='black', hatch=hatches[2*j])
    else:
        ax1.bar(index[i], technique_B_final[i][0], bar_width, color=plt.get_cmap('tab20')(9), label=f'C5 - GPT-4' if i == 0 else "", edgecolor='black', hatch=hatches[9])
        ax1.bar(index[i], technique_A_final[i][0], bar_width * 0.6, color=plt.get_cmap('tab20')(8), label=f'C5 - GPT-3.5' if i == 0 else "", edgecolor='black', hatch=hatches[8])
ax1.set_ylabel('Percentage', fontsize=18)
ax1.set_xticks(index)
ax1.set_xticklabels(categories, fontsize=18)
# set y labels size
ax1.tick_params(axis='y', labelsize=16)
ax1.tick_params(axis='x', pad=7)
# set limit to 100
ax1.set_ylim(0, 100)

# Plot 2: Overlapping bars for 2 metrics
for i, (technique_a, technique_b) in enumerate(zip(technique_A_2, technique_B_2)):
    for j in range(len(technique_a)):
        ax2.bar(index_2[i] + (j - 2) * bar_width, technique_B_2[i][j], bar_width, color=plt.get_cmap('tab20')(2*j + 1), edgecolor='black', hatch=hatches[2*j + 1])
        ax2.bar(index_2[i] + (j - 2) * bar_width, technique_A_2[i][j], bar_width * 0.6, color=plt.get_cmap('tab20')(2*j), edgecolor='black', hatch=hatches[2*j])
ax2.set_ylabel('Percentage', fontsize=18)
ax2.set_xticks(index_2)
ax2.set_xticklabels(categories_2, fontsize=18)
ax2.tick_params(axis='y', labelsize=16)
ax2.tick_params(axis='x', pad=7)
ax2.set_ylim(0, 30)

# Plot 3: Overlapping bars for single metric with 5 pairs
for i in range(5):
    ax3.bar(index_3_full + i * bar_width_3, technique_B_3_full[i], bar_width_3, yerr=errors_B_full[i], color=plt.get_cmap('tab20')(2*i + 1), edgecolor='black', hatch=hatches[2*i + 1])
    ax3.bar(index_3_full + i * bar_width_3, technique_A_3_full[i], bar_width_3 * 0.6, yerr=errors_A_full[i], color=plt.get_cmap('tab20')(2*i), edgecolor='black', hatch=hatches[2*i])

ax3.set_ylabel('Absolute', fontsize=18)
ax3.set_xticks(index_3_full + bar_width_3 * 2)
ax3.set_xticklabels(categories_3, fontsize=18)
ax3.tick_params(axis='y', labelsize=16)
ax3.tick_params(axis='x', pad=7)
ax3.set_ylim(0, 140)

# Customizing the shared legend
handles, labels = ax1.get_legend_handles_labels()
unique_labels = dict(zip(labels, handles))

# bbox_to_anchor = (0.5, 1.02)
# fig.legend(loc="upper center", bbox_to_anchor=bbox_to_anchor, ncol=5, fontsize=14)
# plt.tight_layout(rect=[0, 0, 1, 0.9])

bbox_to_anchor = (1, 0.5)
fig.legend(loc="center right", bbox_to_anchor=bbox_to_anchor, ncol=1, fontsize=14)
plt.tight_layout(rect=[0, 0, 0.9, 1])

# plt.show()
plt.savefig('../plots/ccs_icse/plot.pdf', dpi=300)
