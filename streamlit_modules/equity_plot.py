import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
# ✅ Plotting function
def plot_equity_vs_index(equity_curve, index_curve, dates):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(dates, equity_curve, label='Equity Curve', linewidth=2)
    ax.plot(dates, index_curve, label='Index Curve (CAGR)', linestyle='--', linewidth=2)
    ax.set_title('Equity vs Index Curve (Normalized)')
    ax.set_xlabel('Date')
    ax.set_ylabel('Value')
    ax.grid(True)
    ax.legend()
    return fig
def double_axis_plot(dates, equity_curve, index_curve):
    fig, ax1 = plt.subplots(figsize=(10, 5))

    # Plot equity on left Y-axis
    color1 = 'tab:blue'
    ax1.set_xlabel('Date')
    ax1.set_ylabel('Equity Curve', color=color1)
    ax1.plot(dates, equity_curve, color=color1, label='Equity Curve', linewidth=2)
    ax1.tick_params(axis='y', labelcolor=color1)

    # Plot index on right Y-axis
    ax2 = ax1.twinx()
    color2 = 'tab:red'
    ax2.set_ylabel('Index Curve', color=color2)
    ax2.plot(dates, index_curve, color=color2, label='Index Curve', linewidth=2, linestyle='--')
    ax2.tick_params(axis='y', labelcolor=color2)

    # Title & Grid
    fig.tight_layout()
    fig.suptitle('Equity vs Index (Dual Y-Axis)', fontsize=14)
    fig.subplots_adjust(top=0.9)
    ax1.grid(True)

    return fig