"""
Vowel Balance
Given a string, determine whether the number of vowels in the first half of the string is equal to the number of vowels in the second half.

The string can contain any characters.
The letters a, e, i, o, and u, in either uppercase or lowercase, are considered vowels.
If there's an odd number of characters in the string, ignore the center character.

Link: https://www.freecodecamp.org/learn/daily-coding-challenge/08-11
"""

def is_balanced(s):
    vowels = ['a','e','i','o','u']
    print(s.len)            

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from helpers.run_tests import run_tests

run_tests(is_balanced, [
    """from unittest import TestCase
TestCase().assertIs(is_balanced("racecar"), True)""",
    """from unittest import TestCase
TestCase().assertIs(is_balanced("Lorem Ipsum"), True)""",
    """from unittest import TestCase
TestCase().assertIs(is_balanced("Kitty Ipsum"), False)""",
    """from unittest import TestCase
TestCase().assertIs(is_balanced("string"), False)""",
    """from unittest import TestCase
TestCase().assertIs(is_balanced(" "), True)""",
    """from unittest import TestCase
TestCase().assertIs(is_balanced("abcdefghijklmnopqrstuvwxyz"), False)""",
    """from unittest import TestCase
TestCase().assertIs(is_balanced("123A#b!E&*456-o.U"), True)""",
])
