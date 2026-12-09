from grades import average

def test_normal_list():
    assert average([80, 90, 100]) == 90

def test_single_grade():
    assert average([75]) == 75

def test_empty_list():
    # Rule for this lab: an empty list returns 0
    assert average([]) == 0

def test_negative_grade():
    # What if a grade is negative? The function should still do simple math.
    assert average([-10, 10]) == 0
