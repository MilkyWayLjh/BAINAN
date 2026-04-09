from common.base import *


class LoginPage(Base):
    def __init__(self, browser='chrome', env='pre'):
        super().__init__(browser)
        self.env = env
        if env.lower() == 'pre':
            self.base_browser(env='pre')
        elif env.lower() == 'prod':
            self.base_browser(env='prod')
        else:
            raise Exception('请输入正确的环境参数')

    def go_login_page(self, locator):
        """进入登录页面"""
        self.base_click(locator)

    def input_username(self, locator, username):
        """输入用户名"""
        self.base_clear(locator)
        self.base_send_keys(locator, username)

    def input_password(self, locator, password):
        """输入密码"""
        self.base_clear(locator)
        self.base_send_keys(locator, password)

    def click_login(self, locator):
        """点击登录按钮"""
        self.base_click(locator)

    def choose_system(self, locator):
        """选择系统"""
        self.base_click(locator)

    def get_userinfo(self, locator):
        """获取用户信息"""
        return self.base_get_text(locator)

    def system_info(self, locator):
        """获取系统信息"""
        return self.base_get_text(locator)

    # 一个组合业务方法：执行登录流程
    def login(self, username='13219739608', password='tjdx8888'):
        if self.env == 'pre':
            self.go_login_page((By.CSS_SELECTOR, '#app > div > div > div.mg > button > span'))
            self.input_username((By.CSS_SELECTOR, '#LoginInput_UserNameOrEmailAddress'), username)
            self.input_password((By.CSS_SELECTOR, '#LoginInput_Password'), password)
            self.click_login((By.CSS_SELECTOR, '#mobileForm > div.d-grid.gap-2 > button'))
            self.choose_system((By.CSS_SELECTOR, '#app > div > div.nav-container > div.app-content > div > div '
                                                 '> div:nth-child(1) > div'))
        elif self.env == 'prod':
            self.go_login_page((By.CSS_SELECTOR, '#app > div > div > div.mg > button > span'))
            self.input_username((By.CSS_SELECTOR, '#LoginInput_UserNameOrEmailAddress'), username)
            self.input_password((By.CSS_SELECTOR, '#LoginInput_Password'), password)
            self.click_login((By.CSS_SELECTOR, '#mobileForm > div.d-grid.gap-2 > button'))
            self.choose_system((By.CSS_SELECTOR, '#app > div > div.nav-container > div.app-content > div > div '
                                                 '> div:nth-child(1) > div'))
        else:
            self.log.error('当前非项目环境,无法登录系统!')


if __name__ == '__main__':
    lg = LoginPage()
    # lg = LoginPage(env='prod')
    lg.login()
    # 打印用户信息
    print(lg.get_userinfo((By.CLASS_NAME, 'username')))
    # 打印系统信息
    print(lg.system_info((By.CSS_SELECTOR, '#app > div > div.menu-container > ul > div:nth-child(1) > div > div')))
    lg.base_quit(2)
