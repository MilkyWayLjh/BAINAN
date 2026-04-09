from common.base import *
from page.demo_page.login_page import LoginPage


# class MapPage(Base):
#     def __init__(self, browser='chrome', env='pre'):
#         super().__init__(browser)
#         self.env = env
#         if env.lower() == 'pre':
#             self.base_browser(env='pre')
#         elif env.lower() == 'prod':
#             self.base_browser(env='prod')
#         else:
#             raise Exception('请输入正确的环境参数')
class MapPage(LoginPage):
    def go_map_management_page(self):
        self.base_browser('https://tenantweb-pre.tongji.cq.cn:12080/cleaner/cleanRobotMapManagement/cleanRobotMapList')

    def map_query(self):
        self.base_send_keys((By.CSS_SELECTOR, '.el-input__inner'), '五楼')
        self.base_key_action('backspace', (By.CSS_SELECTOR, '.el-input__inner'))
        self.base_key_action('ctrl_a', (By.CSS_SELECTOR, '.el-input__inner'))
        self.base_key_action('ctrl_x', (By.CSS_SELECTOR, '.el-input__inner'))
        self.base_key_action('ctrl_v', (By.CSS_SELECTOR, '.el-input__inner'))
        self.base_click((By.CSS_SELECTOR, '#content-box > div.bt-group.serch-box > div > button:nth-child(1)'))
        sleep(1)
        self.base_click((By.CSS_SELECTOR, '#content-box > div.bt-group.serch-box > div > button:nth-child(2)'))

    def map_draw_path(self):
        # 自动化方式暂无法进行绘制路径和绘制区域的模拟
        self.base_click((By.XPATH, '//*[@id="content-box"]/div[2]/div/div[1]/div[3]/div/div[1]/div/table/tbody/tr[2]'
                                   '/td[10]/div/div/button[3]/span'))
        sleep(1)
        self.base_mouse_action('drag_and_drop_by_offset',
                               ele=(By.CSS_SELECTOR, '#map'),
                               xoffset=100, yoffset=100)


# lg = LoginPage()
m = MapPage()
m.login()
m.go_map_management_page()
sleep(1)
# m.base_send_keys((By.CLASS_NAME, 'el-input__inner'), '五楼')
# m.base_send_keys((By.CSS_SELECTOR, '.el-input__inner'), '五楼')
# m.base_send_keys((By.CSS_SELECTOR, 'input[id^="el-id-"]'), '五楼')
# m.base_send_keys((By.XPATH, '//input[contains(@id,"el-id-")]'), '五楼')
# m.base_send_keys((By.XPATH, '//*[@class="el-input__inner"]'), '五楼')
# m.base_send_keys((By.XPATH, '//*[@id="content-box"]/div[1]/span/div/div/input'), '五楼')
# m.base_send_keys((By.XPATH, '/html/body/div[1]/div/div[2]/div[1]/div/div[2]/div[1]/span/div/div/input'), '五楼')
# m.map_query()
# m.map_draw_path()
m.base_quit(2)

# 问题：主流程跨多页面执行时，因为构造函数，不能同时调用多个page类，实例对象。会导致同时运行多个浏览器driver，如何解决？
