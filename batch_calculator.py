"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    result = 0
    status = "unknown"
    error_code = ""
    a = 0
    b = 0

    if operation != "add" and operation != "subtract" and operation != "multiply" and operation != "divide":
        status = "ERROR"
        result = ""
        error_code = "UNKNOWN_OPERATION"
        return (status, result, error_code)

    
    try:
        a = int(a_text)
    except(ValueError, TypeError):
        status = "ERROR"
        result = ""
        error_code = "INVALID_NUMBER"
        return (status, result, error_code)
    

    try:
        b = int(b_text)
    except(ValueError, TypeError):
        status = "ERROR"
        result = ""
        error_code = "INVALID_NUMBER"
        return (status, result, error_code)

    print(a)
    print(b)


    if operation == "divide" and b_text == "0":
        status = "ERROR"
        result = ""
        error_code = "INVALID_NUMBER"
        return (status, result, error_code)





    if a_text == "" or b_text == "":
        status = "ERROR"
        result = ""
        error_code = "INVALID_NUMBER"
    elif operation == "add":
        status = "OK"
        result = add(a, b)
    elif operation == "subtract":
        status = "OK"
        result = subtract(a, b)
    elif operation == "multiply":
        status = "OK"
        result = multiply(a, b)
    elif operation == "divide" and b == 0:
        status = "ERROR"
        result = ""
        error_code = "DIVISION_BY_ZERO"
    elif operation == "divide":
        status = "OK"
        result = divide(a, b)
    else:
        status = "ERROR"
        result = ""
        error_code = "UNKNOWN_OPERATOR"

    return (status, result, error_code)
    """raise NotImplementedError("Complete process_calculation for the coursework")"""
