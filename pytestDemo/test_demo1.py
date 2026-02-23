import pytest
def test_first():
    print("hello")
    
def test_second():
    print("good morning")

def test_second_try():
    print("passing the test case in demo1")

@pytest.mark.smoke
def test_retry1():
    print("I'm a smoke test case in demo1")

@pytest.mark.xfail
def test_dependent():
    print("I'm a dependent test case in demo1")