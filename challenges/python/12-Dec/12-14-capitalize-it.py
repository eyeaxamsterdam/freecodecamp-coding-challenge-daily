"""
Capitalize It
Given a string title, return a new string formatted in title case using the following rules:

Capitalize the first letter of each word.
Make all other letters in each word lowercase.
Words are always separated by a single space.

Link: https://www.freecodecamp.org/learn/daily-coding-challenge/12-14
"""

def title_case(title):
    return ' '.join(w.capitalize() for w in title.split())

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from helpers.run_tests import run_tests

run_tests(title_case, [
    """from unittest import TestCase
TestCase().assertEqual(title_case("hello world"), "Hello World")""",
    """from unittest import TestCase
TestCase().assertEqual(title_case("the quick brown fox"), "The Quick Brown Fox")""",
    """from unittest import TestCase
TestCase().assertEqual(title_case("JAVASCRIPT AND PYTHON"), "Javascript And Python")""",
    """from unittest import TestCase
TestCase().assertEqual(title_case("AvOcAdO tOAst fOr brEAkfAst"), "Avocado Toast For Breakfast")""",
])
