import pytest
from common.data_operation import DataOperation
from page.demo_page.login_page import LoginPage
# from page.discover_page import DiscoverPage
# from page.word_page import WordPage


# 登录模块
@pytest.fixture()
def login():
    lg = LoginPage()
    yield lg
    lg.base_quit()


def get_data(filename):
    do = DataOperation(filename)
    data = do.get_json_data()
    # data = [do.get_json_data()[1]]
    return data


@pytest.fixture(params=get_data('login_data1.json'))
def login_data(request):
    return request.param


# 发现-搜索模块
@pytest.fixture()
def discover():
    discover = DiscoverPage()
    yield discover
    discover.quit()


# 我的模块-浏览我喜欢和歌单操作
@pytest.fixture()
def my():
    my = WordPage()
    yield my
    my.quit()


pytest.assume(1+1 == 2)
pytest.assume("test" in "testing")
