import pytest
from page.demo_page.login_page import LoginPage


class TestLogin:
    @pytest.mark.parametrize("username, password, expected", [
        ("correct_user", "correct_pass", "success"),  # 成功用例
        ("wrong_user", "wrong_pass", "Invalid credentials"),  # 失败用例
        ("", "somepass", "Username is required"),  # 用户名为空
    ])
    def test_login(self, username, password, expected):
        # 初始化登录页面
        login_page = LoginPage()

        # 执行登录操作
        login_page.login(username, password)

        # 断言结果
        if expected == "success":
            # 验证登录成功后跳转到了首页
            assert "dashboard" in login_page.driver.current_url
        else:
            # 验证页面上显示了预期的错误信息
            error_msg = login_page.get_error_message()
            assert expected in error_msg


if __name__ == '__main__':
    pass
