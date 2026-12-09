# AI Usage Log

## Entry 1 - Week 1 Lab
- Tool: DeepSeek
- What I asked: I asked DeepSeek to write a Python function `average(grades)` that returns the average of a list of numbers.
- What it gave me: A function that returns 0 if the list is empty, and otherwise returns `sum(grades) / len(grades)`.
- What was wrong or missing: Nothing was wrong with the function itself. It already handled the empty-list case correctly.
- How I checked it: I created `test_grades.py` with the three tests from the lab (normal list, single grade, empty list) and ran `py -m pytest -v`. All three passed. I then added another test to cover a case the given `test_grades.py` code did not test for (a negative grade mixed with a positive grade). I re-ran pytest and all four tests passed.
- What I changed: I did not change the AI-generated function. I only added another test to cover a case the given `test_grades.py` code did not test for (a negative grade mixed with a positive grade).