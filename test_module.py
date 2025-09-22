import unittest
import matplotlib
from medical_data_visualizer import draw_cat_plot, draw_heat_map

class MedicalDataVisualizerTests(unittest.TestCase):

    def test_cat_plot_returns_figure(self):
        fig = draw_cat_plot()
        self.assertIsInstance(fig, matplotlib.figure.Figure)

    def test_heat_map_returns_figure(self):
        fig = draw_heat_map()
        self.assertIsInstance(fig, matplotlib.figure.Figure)


if __name__ == "__main__":
    unittest.main()
