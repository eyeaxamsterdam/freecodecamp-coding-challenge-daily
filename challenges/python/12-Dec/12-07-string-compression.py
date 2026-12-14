"""
String Compression
Given a string sentence, return a compressed version of the sentence where consecutive duplicate words are replaced by the word followed with the number of times it repeats in parentheses.

Only consecutive duplicates are compressed.
Words are separated by single spaces.

For example, given "yes yes yes please", return "yes(3) please".

Link: https://www.freecodecamp.org/learn/daily-coding-challenge/12-07
"""

def compress_string(sentence):
    final_arr = []
    arr = sentence.split(' ')
    count = 0
    def checkwords(w1,w2):
        return w1 == w2
    for index,word in enumerate(arr):
        if index < len(arr) - 1 and checkwords(word,arr[index +1]):
            count += 1
        else:
            if (count > 0):
                final_arr.append(f'{word}({count + 1})')
            else:
                final_arr.append(word)
            count = 0
    return ' '.join(final_arr)

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from helpers.run_tests import run_tests

run_tests(compress_string, [
    """from unittest import TestCase
TestCase().assertEqual(compress_string("yes yes yes please"), "yes(3) please")""",
    """from unittest import TestCase
TestCase().assertEqual(compress_string("I have have have apples"), "I have(3) apples")""",
    """from unittest import TestCase
TestCase().assertEqual(compress_string("one one three and to the the the the"), "one(2) three and to the(4)")""",
    """from unittest import TestCase
TestCase().assertEqual(compress_string("route route route route route route tee tee tee tee tee tee"), "route(6) tee(6)")""",
])
