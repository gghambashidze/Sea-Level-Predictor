import unittest
import sea_level_predictor


class SeaLevelTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = "Year"
        self.assertEqual(actual, expected, "Expected xlabel to be 'Year'")

        actual = self.ax.get_ylabel()
        expected = "Sea Level (inches)"
        self.assertEqual(
            actual, expected, "Expected ylabel to be 'Sea Level (inches)'"
        )

    def test_plot_lines(self):
        actual = len(self.ax.get_lines())
        expected = 2
        self.assertEqual(
            actual, expected, "Expected two regression lines on the plot."
        )


if __name__ == "__main__":
    unittest.main()
