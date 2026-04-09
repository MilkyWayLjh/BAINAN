from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.alert import Alert
from time import sleep
from common.logger import Logger
from os import path
import os
import sys


class Base:
    # 初始化方法，打开浏览器, 设置driver
    def __init__(self, browser='chrome'):
        # 初始化日志
        self.log = Logger().init_time_logger()
        # 设置driver
        if browser.lower() == 'chrome':
            # 准备Chrome配置项,设置Chrome浏览器驱动路径,通过获取系统Python根目录(sys.base_prefix),拼接出驱动的路径
            self.options = webdriver.ChromeOptions()
            self.service = ChromeService(executable_path=f"{path.join(sys.base_prefix, 'Scripts', 'chromedriver.exe')}")
            self.driver = webdriver.Chrome(options=self.options, service=self.service)
        elif browser.lower() == 'edge':
            # 准备Edge配置项,设置Edge浏览器驱动路径
            self.options = webdriver.EdgeOptions()
            self.service = EdgeService(executable_path=f"{path.join(sys.base_prefix, 'Scripts', 'msedgedriver.exe')}")
            self.driver = webdriver.Edge(options=self.options, service=self.service)
        else:
            # print('暂不支持该浏览器')
            self.log.error('暂未配置该浏览器驱动')
            self.driver = None
        # 显示等待
        self.wait = WebDriverWait(self.driver, 10, 0.2)

    # 浏览器请求目标网址
    def base_browser(self, url=None, env=None):
        # 区分环境: 项目预发布环境Pre-release environment/项目生产环境production environment/其他网址
        if env == 'pre':
            target_url = 'https://tenantweb-pre.tongji.cq.cn:12080'
        elif env == 'prod':
            target_url = 'https://ro.comlife.com.cn'
        elif env is None and url:
            target_url = url
        else:
            # 当url为空 且env为空或其他值时，抛出异常
            raise ValueError("当env为None或其他值时，url参数不能为空")
        self.driver.get(target_url)
        self.driver.maximize_window()

    # 关闭当前窗口
    def base_close(self, seconds=0):
        sleep(seconds)
        self.driver.close()

    # 关闭浏览器对象
    def base_quit(self, seconds=0):
        sleep(seconds)
        self.driver.quit()

    # 定位单个元素
    def base_find_element(self, locator):
        """
        定位单个元素
        :param locator: 定位器,元组类型
        :return: WebElement对象|None
        """
        try:
            return self.wait.until(EC.presence_of_element_located(locator), message='元素定位失败')
        except Exception as e:
            # print(e)
            self.log.error(e)
            return None

    # 定位多个元素
    def base_find_elements(self, locator):
        """
        定位多个元素
        :param locator: 定位器
        :return: WebElement对象列表|None
        """
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator), message='元素定位失败')
        except Exception as e:
            self.log.error(e)
            return []

    # 点击操作
    def base_click(self, locator):
        # self.wait.until(EC.element_to_be_clickable(locator), message='元素不可点击').click()
        self.base_find_element(locator).click()

    # 写入内容
    def base_send_keys(self, locator, content):
        self.base_find_element(locator).send_keys(content)

    # 清空文本操作
    def base_clear(self, locator):
        element = self.base_find_element(locator)
        if element:
            element.clear()

    # 获取文本内容
    def base_get_text(self, locator):
        return self.base_find_element(locator).text

    # 获取元素大小
    def base_get_size(self, locator):
        return self.base_find_element(locator).size

    # 判断元素是否可见
    def base_is_displayed(self, locator):
        return self.base_find_element(locator).is_displayed()

    # 判断元素是否可用
    def base_is_enabled(self, locator):
        return self.base_find_element(locator).is_enabled()

    # 获取页面title
    def base_get_title(self):
        return self.driver.title

    # 获取当前页面URL
    def base_get_current_url(self):
        return self.driver.current_url

    # 获取元素属性，默认获取元素标签结构
    def base_get_attribute(self, locator, name='outerHTML'):
        """
        获取标签属性值
        :param locator: 定位器
        :param name: 属性名
        :return:
        """
        element = self.base_find_element(locator)
        if element:
            return element.get_attribute(name)

    # 下拉框操作
    def base_select(self, locator, method, values):
        """
        下拉框操作
        :param locator: 定位器
        :param method: 1:索引 2:value值 3:文本
        :param values: 索引值 value值 文本内容
        :return:
        """
        select = Select(self.base_find_element(locator))
        if select:
            if method == 1:
                select.select_by_index(values)
            elif method == 2:
                select.select_by_value(values)
            elif method == 3:
                select.select_by_visible_text(values)
            else:
                self.log.error('没有此方法')

    # 获取警告框文本
    def base_alert_get_text(self):
        alert = self.driver.switch_to.alert
        text = alert.text
        return text

    # 警告框确认
    def base_alert_accept(self):
        alert = Alert(self.driver)
        alert.accept()

    # 警告框取消
    def base_alert_dismiss(self):
        alert = Alert(self.driver)
        alert.dismiss()

    # 警告框输入框输入内容
    def base_alert_send_keys(self, content):
        alert = Alert(self.driver)
        alert.send_keys(content)

    # toast弹窗文本获取
    def base_get_toast_text(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator)).text

    # 滚动条到浏览器的最底部
    def base_scroll_bottom(self):
        js = 'window.scrollTo(0, document.body.scrollHeight)'
        self.driver.execute_script(js)

    # 滚动条到浏览器的最顶部
    def base_scroll_top(self):
        js = 'window.scrollTo(0, 0)'
        self.driver.execute_script(js)

    # 聚焦到某个元素位置
    def base_focus(self, locator):
        js = "arguments[0].scrollIntoView()"
        target = self.base_find_element(locator)
        self.driver.execute_script(js, target)

    # 浏览器截图
    def base_screenshot(self, filename):
        img_dir = path.join(path.abspath('../'), 'log')
        full_path = path.join(img_dir, filename)
        self.driver.save_screenshot(full_path)
        # 记录截图成功日志
        self.log.info(f"截图成功,保存路径为{full_path}")

    # 文件上传
    def base_upload(self, locator, filename):
        """
        上传文件
        :param locator: 定位器
        :param filename: 文件名, 默认放在data/upload目录下. 如果写入的是文件绝对路径, 直接输入路径需要在路径前加 r
        :return:
        """
        if ':' not in filename:
            # 认为只输入文件名
            full_path = path.join(path.abspath('../data/upload'), filename)
            self.base_find_element(locator).send_keys(full_path)
        else:
            # 则认为输入绝对路径, 直接输入路径需要在路径前加 r
            self.base_find_element(locator).send_keys(filename)

    # 资源下载(chrome/edge)
    def base_download(self, browser='chrome'):
        # self.log = Logger().init_time_logger()
        # 资源下载需要重新设置driver 再启动浏览器后下载
        # 动态生成下载的路径
        download_path = path.abspath('../data/download')
        prefs = {
            'profile.default_content_settings.popups': 0,  # 取消弹窗
            'download.default_directory': download_path,  # 设置下载路径
            "download.prompt_for_download": False,  # 禁用下载提示
            "download.directory_upgrade": True,  # 允许下载到指定目录
            "safebrowsing.enabled": True  # 启用安全浏览
        }
        if browser.lower() == 'chrome':
            self.options = webdriver.ChromeOptions()
            self.options.add_experimental_option('prefs', prefs)
            self.service = ChromeService(executable_path=f"{path.join(sys.base_prefix, 'Scripts', 'chromedriver.exe')}")
            self.driver = webdriver.Chrome(options=self.options, service=self.service)
        elif browser.lower() == 'edge':
            self.options = webdriver.EdgeOptions()
            self.options.add_experimental_option('prefs', prefs)
            self.service = EdgeService(executable_path=f"{path.join(sys.base_prefix, 'Scripts', 'msedgedriver.exe')}")
            self.driver = webdriver.Edge(options=self.options, service=self.service)
        else:
            self.log.error('暂未配置该浏览器驱动')
            self.driver = None

        self.wait = WebDriverWait(self.driver, 10, 0.2)

        # 再启动浏览器 点击下载链接或按钮
        '''
        base = Base()
        base.base_download()
        base.base_browser
        ...
        base.base_click()
        注意要检查文件是否下载成功，可以用os.listdir()
        '''

    # 多窗口标签页切换
    def base_switch_window(self, index):
        """
        多窗口标签页切换
        :param index: 索引, 从0开始 (0:第一个标签页窗口, 1:第二个标签页窗口)
        :return:
        """
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[index])

    # frame切换
    def base_switch_frame(self, method='frame', locator=None):
        """
        frame切换
        :param method: frame:切换frame, parent:切换到上一级frame, default:切换到默认frame(主frame)
        :param locator: 定位器, 不填则为None
        :return:
        """
        frame_element = self.base_find_element(locator)
        if method == 'frame':
            self.driver.switch_to.frame(frame_element)
        elif method == 'parent':
            self.driver.switch_to.parent_frame()
        elif method == 'default':
            self.driver.switch_to.default_content()
        else:
            self.log.error('暂不支持此方法')

    # 鼠标操作
    def base_mouse_action(self, method, **kwargs):
        """
        鼠标操作
        :param method: 鼠标操作方法
        **kwargs: 关键字参数, 定位器1, 定位器2, x轴偏移量, y轴偏移量, 时间/秒
        :return:
        """
        action = ActionChains(self.driver)
        ele = self.base_find_element(locator=kwargs['locator']) if 'locator' in kwargs else None
        to_ele = self.base_find_element(locator=kwargs['to_locator']) if 'to_locator' in kwargs else None
        method_dict = {
            'click': lambda: action.click(ele),
            'double_click': lambda: action.double_click(ele),
            'context_click': lambda: action.context_click(ele),
            'click_and_hold': lambda: action.click_and_hold(ele),
            'move_by_offset': lambda: action.move_by_offset(
                xoffset=kwargs['xoffset'],
                yoffset=kwargs['yoffset']),
            'move_to_element': lambda: action.move_to_element(to_ele),
            'move_to_element_with_offset': lambda: action.move_to_element_with_offset(
                to_ele,
                xoffset=kwargs['xoffset'],
                yoffset=kwargs['yoffset']),
            'drag_and_drop': lambda: action.drag_and_drop(ele, to_ele),
            'drag_and_drop_by_offset': lambda: action.drag_and_drop_by_offset(
                    ele,
                    xoffset=kwargs['xoffset'],
                    yoffset=kwargs['yoffset']),
            'release': lambda: action.release(ele),
            'pause': lambda: action.pause(seconds=kwargs['seconds']),
        }
        try:
            method_dict[method]()
            action.perform()
        except Exception as e:
            self.log.error(f'鼠标操作失败, 原因为: {e}')

    # 键盘操作
    def base_key_action(self, method, locator):
        """
        键盘操作
        :param method: 键盘操作方法
        :param locator: 元素定位器
        :return:
        """
        ele = self.base_find_element(locator)
        method_dict = {
            'backspace': lambda: ele.send_keys(Keys.BACKSPACE),
            'space': lambda: ele.send_keys(Keys.SPACE),
            'enter': lambda: ele.send_keys(Keys.ENTER),
            'tab': lambda: ele.send_keys(Keys.TAB),
            'esc': lambda: ele.send_keys(Keys.ESCAPE),
            'shift': lambda: ele.send_keys(Keys.SHIFT),
            'alt': lambda: ele.send_keys(Keys.ALT),
            'ctrl': lambda: ele.send_keys(Keys.CONTROL),
            'ctrl_a': lambda: ele.send_keys(Keys.CONTROL, 'a'),
            'ctrl_c': lambda: ele.send_keys(Keys.CONTROL, 'c'),
            'ctrl_x': lambda: ele.send_keys(Keys.CONTROL, 'x'),
            'ctrl_v': lambda: ele.send_keys(Keys.CONTROL, 'v'),
            'f1': lambda: ele.send_keys(Keys.F1),
            'f2': lambda: ele.send_keys(Keys.F2),
            'f5': lambda: ele.send_keys(Keys.F5),
            'f11': lambda: ele.send_keys(Keys.F11),
            'f12': lambda: ele.send_keys(Keys.F12),
            'up': lambda: ele.send_keys(Keys.UP),
            'down': lambda: ele.send_keys(Keys.DOWN),
            'left': lambda: ele.send_keys(Keys.LEFT),
            'right': lambda: ele.send_keys(Keys.RIGHT),
        }
        try:
            method_dict[method]()
        except Exception as e:
            self.log.error(f'键盘操作失败, 原因为: {e}')


if __name__ == '__main__':
    base = Base()

    base.base_browser('https://www.jq22.com/yanshi23642')
    base.driver.switch_to.frame('iframe')
    source = base.base_find_element((By.CSS_SELECTOR, '.slider-btn'))
    ac = ActionChains(base.driver)
    ac.click_and_hold(source)
    ac.move_by_offset(270, 0).release().perform()
    print(base.base_get_toast_text((By.CLASS_NAME, "layui-layer-content")))
    # base.base_screenshot('slider.png')
    print(os.listdir('../log'))

    # # 资源下载
    # base.base_download()
    # base.base_browser('https://app.bilibili.com/?spm_id_from=333.1007.0.0')
    # base.base_click((By.CSS_SELECTOR, '#download-link > a.dt-btn.btn-pc.bg-pc'))
    # # 检查文件是否下载成功
    # while True:
    #     if 'bili_win-install.exe' in os.listdir('../data/download'):
    #         base.log.info('下载成功')
    #         break
    #     sleep(3)
    #     base.log.info('等待下载中...')

    base.base_quit(2)

    # # 获取当前解释器路径
    # interpreter_path = sys.executable
    # print(interpreter_path)
    # print(path.dirname(interpreter_path))
    # chrome_driver_path = path.join(path.dirname(interpreter_path), 'Scripts', 'chromedriver.exe')
    # edge_driver_path = path.join(path.dirname(interpreter_path), 'Scripts', 'msedgedriver.exe')
    # print(chrome_driver_path, edge_driver_path, sep='\n')
    # print(path.join(path.dirname(sys.executable), 'Scripts', 'chromedriver.exe'))
    # # 获取系统Python根目录
    # print(sys.base_prefix)
    # print(path.join(sys.base_prefix, 'Scripts', 'chromedriver.exe'))
