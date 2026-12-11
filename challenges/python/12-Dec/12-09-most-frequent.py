"""
Most Frequent
Given an array of elements, return the element that appears most frequently.

There will always be a single most frequent element.

Link: https://www.freecodecamp.org/learn/daily-coding-challenge/12-09
"""
from collections import Counter
def most_frequent(arr):
    counts = Counter(arr)
    return counts.most_common(1)[0][0]

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from helpers.run_tests import run_tests

run_tests(most_frequent, [
    """from unittest import TestCase
TestCase().assertEqual(most_frequent(["a", "b", "a", "c"]), "a")""",
    """from unittest import TestCase
TestCase().assertEqual(most_frequent([2, 3, 5, 2, 6, 3, 2, 7, 2, 9]), 2)""",
    """from unittest import TestCase
TestCase().assertIs(most_frequent([True, False, "False", "True", False]), False)""",
    """from unittest import TestCase
TestCase().assertEqual(most_frequent([40, 20, 70, 30, 10, 40, 10, 50, 40, 60]), 40)""",
])
