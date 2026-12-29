\# Comparison (step 2)

My 8 cases covered the main rules. The AI list had 25 cases and added boundary values (49.99, 50, 99.99, 69.99, 70), negative and decimal quantities, negative price and coupon with discount. It assumed items were tuples, but the code uses dicts.



\# Prompts

1\. "Write test cases for cart\_total(items, coupon=None) based only on the requirements..."

2\. Improved: "Write pytest tests... Each item is a dict like {"price": 10.0, "qty": 2}, not a tuple. Do not change cart.py."

Why: the first prompt did not describe the input format, so the AI guessed it wrong.

3\. Review: "Review this code and its tests against these requirements. List bugs, missing tests or risks. Do not rewrite the code."



\# Review findings (step 6)

\- Float error at 100 and 50: valid, breaks R3, R4, R6. Fixed and tested.

\- True, NaN and inf accepted: valid but low risk. Not fixed.

\- qty 2.0 and empty coupon "": unclear in the requirements. Not changed.





\# Reflection

Where the AI helped: it suggested boundary values I had not tested, wrote the pytest file, told me step by step how to change cart.py, and reviewed the final code.



Where it was wrong or incomplete: its first test cases assumed items were tuples, but the code uses dictionaries. Its 25 tests also missed a floating point bug: 30.90 + 33.30 + 35.80 should equal 100.00, but Python gives a value slightly below it, so the customer got no discount. A second review found this. I added a test, saw it fail (100.00 instead of 90.00), fixed it with round(), and then all 26 tests passed.



What I learned: passing tests do not prove that code is correct. Boundary values should also be tested with several items, and every AI answer needs to be checked by running it.



Tools: Claude Code did not work with my free account, so I used the Claude chat, and I edited the files and ran the tests and git commands myself with its step-by-step help.





