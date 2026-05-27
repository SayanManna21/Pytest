import pytest

@pytest.fixture(scope="module")
def pretest():
    print("setup sayan done")
    # return "pass"

@pytest.fixture(scope="function")
def posttest():
    print("again setup done")
    yield
    print("teardown done")

def test_mytest(pretest,posttest):
    print("hello world")
    # assert pretest == "pass"

def test_twill(pretest,posttest):
    print("hello world my boy")