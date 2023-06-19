import unittest
from unittest.mock import patch

import pandas as pd
from matplotlib import pyplot as plt

from src.classes.visualizer import Visualizer


class TestVisualizer(unittest.TestCase):
    def setUp(self):
        self.visualizer = Visualizer()
        self.plot_data = [
            pd.Series([1, 2, 3]),
            pd.Series([4, 5, 6])
        ]

    def test_add_plot(self):
        # Test adding a single plot
        self.visualizer.add_plot("first", self.plot_data)
        self.assertEqual(len(self.visualizer.plots), 1)

        # Test adding multiple plots
        self.visualizer.add_plot("second", self.plot_data)
        self.visualizer.add_plot("third", self.plot_data)
        self.assertEqual(len(self.visualizer.plots), 3)

    def test_remove_plots(self):
        # Test removing plots when there are no plots
        self.visualizer.remove_plots()
        self.assertEqual(len(self.visualizer.plots), 0)

        # Test removing plots when there are plots
        self.visualizer.add_plot("test", self.plot_data)
        self.visualizer.remove_plots()
        self.assertEqual(len(self.visualizer.plots), 0)

    @patch('matplotlib.pyplot.show')
    def test_show_single_plot(self, mock_show):
        self.visualizer.add_plot("test", self.plot_data)
        self.visualizer.show('Title', 'Description')

        mock_show.assert_called_once()

    @patch('matplotlib.pyplot.show')
    def test_show_multiple_plots(self, mock_show):
        self.visualizer.add_plot("first", self.plot_data)
        self.visualizer.add_plot("second", self.plot_data)
        self.visualizer.add_plot("third", self.plot_data)
        self.visualizer.show('Title', 'Description')

        mock_show.assert_called_once()

    @patch('matplotlib.pyplot.show')
    def test_show_title_and_description(self, mock_show):
        self.visualizer.add_plot("test", self.plot_data)
        self.visualizer.show("Title", "Description")

        fig = plt.gcf()

        mock_show.assert_called_once()
        self.assertEqual(fig.texts[0].get_text(), "Title")
        self.assertEqual(fig.texts[1].get_text(), "Description")

    @patch('matplotlib.pyplot.show')
    def test_show_empty_plots(self, mock_show):
        self.visualizer.show("Title", "Description")
        mock_show.assert_not_called()


    def test_calc_ordinals(self):
        self.visualizer.add_plot("first", self.plot_data)
        rows, cols = self.visualizer._calc_ordinals()
        self.assertEqual(rows, 1)
        self.assertEqual(cols, 1)

        self.visualizer.add_plot("second", self.plot_data)
        rows, cols = self.visualizer._calc_ordinals()
        self.assertEqual(rows, 2)
        self.assertEqual(cols, 1)

        self.visualizer.add_plot("third", self.plot_data)
        rows, cols = self.visualizer._calc_ordinals()
        self.assertEqual(rows, 2)
        self.assertEqual(cols, 2)

        self.visualizer.add_plot("fourth", self.plot_data)
        rows, cols = self.visualizer._calc_ordinals()
        self.assertEqual(rows, 2)
        self.assertEqual(cols, 2)


if __name__ == '__main__':
    unittest.main()
