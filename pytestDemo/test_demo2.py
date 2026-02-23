import pytest

@pytest.mark.skip
def test_failed_check():
    msg = "hello"
    assert msg == "hi" , "test case failed in assertion"

def test_try():
    print("passing the test case in demo2")
@pytest.mark.smoke
def test_retry2():
    print("I'm a smoke case in demo2")