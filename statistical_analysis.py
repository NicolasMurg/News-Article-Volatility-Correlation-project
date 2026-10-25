import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from math import *
def displayPlotInfo(num_plots,x_column,y_column,dfs):
    fig, ax = plt.subplots(ceil(sqrt(num_plots)),ceil(sqrt(num_plots)),figsize=(10,5))
    if  ceil(sqrt(num_plots))== 1:
        axes = [ax]
    else:
        axes = ax.flatten()
    for i, stock in enumerate(dfs):
        current_ax =axes[i]
        current_ax.plot(dfs[stock][x_column],dfs[stock][y_column],marker='o',color='crimson')
        current_ax.set_title(stock,fontsize=10)
        current_ax.grid(True,linestyle="--",alpha=0.5)
    for index in range(num_plots, len(axes)):
        axes[index].axis('off')
    plt.tight_layout()
    plt.show()