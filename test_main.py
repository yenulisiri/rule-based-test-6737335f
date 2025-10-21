import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_calculator_initialization(self):
        self.assertEqual(self.calculator.result, 0.0)

    def test_calculator_method_exists(self):
        self.assertTrue(callable(self.calculator.Calculator))

    def test_add_positive_numbers(self):
        self.calculator.add(2.5, 3.5)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_positive_and_negative_numbers(self):
        self.calculator.add(5.0, -2.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-2.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(6.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-6.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_get_result(self):
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_clear(self):
        self.calculator.result = 5.0
        self.calculator.clear()
        self.assertIsNone(self.calculator.clear())

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.calculator_ui = CalculatorUI(self.calculator)

    def test_calculator_ui_initialization_with_calculator(self):
        self.assertEqual(self.calculator_ui.calculator, self.calculator)

    def test_calculator_ui_initialization_without_calculator(self):
        calculator_ui = CalculatorUI()
        self.assertIsNone(calculator_ui.calculator)

    def test_calculatorui_method_exists(self):
        self.assertTrue(callable(self.calculator_ui.CalculatorUI))

    def test_start(self):
        self.assertIsNone(self.calculator_ui.start())

    def test_show_menu(self):
        self.assertIsNone(self.calculator_ui.showMenu())

    @patch('main.CalculatorUI.getNumberInput', return_value=5.0)
    def test_get_number_input(self, mock_get_number_input):
        self.assertIsNone(self.calculator_ui.getNumberInput("Enter a number: "))
        #mock_get_number_input.assert_called_once_with("Enter a number: ")

    def test_perform_calculation(self):
        self.assertIsNone(self.calculator_ui.performCalculation("1"))

if __name__ == '__main__':
    unittest.main()