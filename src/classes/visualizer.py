import math
from dataclasses import dataclass
from typing import List

from matplotlib import pyplot as plt
from pandas import Series


@dataclass
class PlotData:
    label: str
    graphs: List[Series]


class Visualizer:
    """A class for visualizing data using Matplotlib."""

    def __init__(self):
        self.plots: List[PlotData] = []

    def add_plot(self, label: str, graphs: List[Series]):
        """
        Add a new plot to the Visualizer object.

        Parameters:
            label (str): The label of the plot.
            graphs (List[Series]): A list of Series objects representing each graph to be plotted.
        """
        self.plots.append(PlotData(label, graphs))

    def remove_plots(self):
        """
        Remove all plots from the Visualizer object.
        """
        self.plots = []

    def show(self, title: str, description: str):
        """
        Display all plots added to the Visualizer object using Matplotlib.

        Args:
            title (str): The title of the plot.
            description (str): The description text of the plot.
        """
        if len(self.plots) == 0:
            return

        rows, cols = self._calc_ordinals()

        fig, axes = plt.subplots(nrows=rows, ncols=cols, figsize=(12, 8))

        fig.suptitle(title, fontsize=16)
        fig.text(0.1, 0.9, description, fontsize=12, ha='left', va='top')

        fig.subplots_adjust(top=0.82, wspace=0.3, hspace=0.3)

        for index, plot in enumerate(self.plots):
            if len(self.plots) > 1:
                ax = axes.flatten()[index]
            else:
                ax = axes

            ax.set_title(plot.label)

            for graph in plot.graphs:
                ax.plot(graph.index, graph.values)

        plt.show()

    def _calc_ordinals(self):
        plots_length = len(self.plots)
        axes_sqrt = math.sqrt(plots_length)

        rows = math.ceil(axes_sqrt)
        cols = round(axes_sqrt)

        return rows, cols
