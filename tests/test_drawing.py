import runpy
import unittest
from unittest.mock import Mock, call, patch


class Spiral(unittest.TestCase):
    def test_drawing_commands(self):
        turtle = Mock()
        with patch.dict("sys.modules", {"turtle": turtle}):
            runpy.run_path("Spiral.py")
        pen = turtle.Turtle.return_value
        self.assertEqual(pen.forward.call_args_list, [call(i * 2) for i in range(200)])
        self.assertEqual(pen.left.call_args_list, [call(91)] * 200)
        colors = pen.color.call_args_list
        self.assertEqual(len(colors), 200)
        self.assertEqual(len({c.args[0] for c in colors}), 8)
        self.assertEqual(colors, colors[:8] * 25)
        turtle.done.assert_called_once_with()
