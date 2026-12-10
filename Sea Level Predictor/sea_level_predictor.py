import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    df = pd.read_csv("epa-sea-level.csv")

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # fit across the full dataset up to 2050
    fit_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_all = np.arange(int(df["Year"].min()), 2051)
    ax.plot(
        x_all,
        fit_all.intercept + fit_all.slope * x_all,
        "r",
        label="1880-2050 trend",
    )

    # fit from 2000 onward up to 2050
    recent = df[df["Year"] >= 2000]
    fit_recent = linregress(recent["Year"], recent["CSIRO Adjusted Sea Level"])
    x_recent = np.arange(2000, 2051)
    ax.plot(
        x_recent,
        fit_recent.intercept + fit_recent.slope * x_recent,
        "g",
        label="2000-2050 trend",
    )

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    ax.legend()

    plt.savefig("sea_level_plot.png")
    return plt.gca()
