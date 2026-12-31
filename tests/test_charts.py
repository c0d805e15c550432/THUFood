import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import pandas as pd
from matplotlib import rc_context
from matplotlib.backends.backend_agg import FigureCanvasAgg

from utils import charts


class ChartTests(unittest.TestCase):
    def test_monthly_labels_clear_top_border(self):
        for values in ([0], [0.01], [115.40, 672.34, 0, 657.26], [999.99] * 12, [5] * 36):
            with self.subTest(values=values), patch.object(charts, "_svg", side_effect=lambda fig: fig):
                months = pd.period_range("2026-01", periods=len(values), freq="M")
                fig = charts.plot_monthly_expenditure(pd.Series(values, index=months))
                canvas = FigureCanvasAgg(fig)
                with rc_context(charts._STYLE):
                    canvas.draw()
                    boxes = [text.get_window_extent(canvas.get_renderer()) for text in fig.axes[0].texts]
                ax = fig.axes[0]
                self.assertEqual(len(boxes), len(values))
                self.assertLess(max(box.y1 for box in boxes), ax.bbox.y1 - 4)
                self.assertTrue(all(a.x1 < b.x0 for a, b in zip(boxes, boxes[1:])))

    def test_both_charts_are_vector_graphics(self):
        amounts = pd.Series([672.34], index=pd.period_range("2026-01", periods=1, freq="M"))
        merchants = pd.DataFrame({"mername": ["测试窗口"], "txamt": [672.34]})
        for svg in (charts.plot_monthly_expenditure(amounts), charts.plot_merchant_spending(merchants)):
            root = ElementTree.fromstring(svg)
            self.assertTrue(root.tag.endswith("}svg"))
            self.assertIsNone(root.find(".//{*}image"))
            self.assertIn("¥672.34", svg)
