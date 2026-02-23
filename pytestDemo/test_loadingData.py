import pytest
@pytest.mark.usefixtures("data_load")
class TestDemo:
    def test_loading(self,data_load):
        print(data_load)

def test_browser_loading(browser_config):
    print(browser_config)