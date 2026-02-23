import pytest
@pytest.fixture()
def setup():
    print("I'll be executing first")
    yield
    print("I'm done executing")
def test_fixture_demo(setup):
    print("I'll be executing after setup")
