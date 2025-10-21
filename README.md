# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, return and store the quotient, and raise ValueError when the divisor is 0 (FR-004).",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of the clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (accept choices 1-6) and accept/validate floating-point number input, handling invalid entries (FR-008).",
      "The system shall execute selected operations (get two numbers, perform operation) and display results in 'num1 operator num2 = result' format (FR-009).",
      "The system shall manage application startup (display welcome message, enter main loop) and graceful termination (display goodbye message) (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Response Time).",
      "Application shall not exceed 50MB of RAM (Memory Usage).",
      "Application shall start within 3 seconds (Startup Time).",
      "System shall handle all input errors gracefully without crashing (Error Handling).",
      "Arithmetic operations shall maintain floating-point precision (Accuracy).",
      "System shall continue operation after handling errors (Recovery).",
      "Menu options shall be clearly labeled and numbered (Interface Usability).",
      "System shall provide immediate feedback for all user actions (Feedback).",
      "Error messages shall be clear and informative (Error Messages).",
      "Users shall be able to return to the main menu after each operation (Navigation).",
      "Application shall follow object-oriented design principles (Code Structure).",
      "Business logic shall be separated from user interface (Modularity).",
      "Code shall include appropriate comments and documentation (Documentation)."
    ],
    "constraints": [
      "Application is limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision.",
      "Must operate on Cross-platform (Windows, macOS, Linux).",
      "Must run in a Python 3.x environment.",
      "Must use a command-line terminal/console interface."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "composition",
        "label": "manages"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "startApplication()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayWelcomeMessage()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "startMainLoop()"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 6,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return currentResult"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(choice='1')"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput('Enter first number:')"
        },
        {
          "order": 9,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(10.5)"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput('Enter second number:')"
        },
        {
          "order": 11,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(5.2)"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(10.5, 5.2)"
        },
        {
          "order": 13,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return 15.7"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayCalculationResult(10.5, '+', 5.2, 15.7)"
        },
        {
          "order": 15,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "loop [continue until '6' (Exit) selected]"
        },
        {
          "order": 16,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(choice='6')"
        },
        {
          "order": 17,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayGoodbyeMessage()"
        },
        {
          "order": 18,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "terminateApplication()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "Primary User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC5"
          },
          {
            "name": "Exit Application",
            "alias": "UC6"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-6737335f/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-6737335f/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
