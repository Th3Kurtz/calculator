# Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910

## What it will do
Add, subtract, multiply and divide two numbers; display the result.
Will also be able to take a file containing calculations and process them.

## How to run it
How to run it: python3 calulator.py. Can also use ./run.sh
Enter the first number, operator (+ - * /), then second number.
The program prints "Result:" followed by the answer
To test, enter 6, then *, then 7. Expect 42.0.
Stop the program with Ctrl+C

## Regression testing/Quality gates
Open a virtual environment with 'source /opt/python-venv/sccm-4910/gin/activate'
Run python3 test_calculator.py
Quality gate: run ./check.sh or equivalent from any directory. Expect 7 passes.
Use 'echo $?' after either test and ensure that '0' is output.
