import sys
import os
from os import path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
print(sys.executable)
print(path.join(path.dirname(sys.executable), 'chromedriver.exe'))
# 打印核心环境信息
print("="*50)
print(f"Python版本：{sys.version}")
print(f"当前Python解释器路径：{os.path.normpath(sys.executable)}")
print(f"当前环境根目录(sys.prefix)：{os.path.normpath(sys.prefix)}")
print(f"系统Python根目录(sys.base_prefix)：{os.path.normpath(sys.base_prefix)}")
print(sys.base_prefix)
print("="*50)

options = webdriver.ChromeOptions()
service = ChromeService(executable_path=f"{path.join(sys.base_prefix, 'Scripts', 'chromedriver.exe')}")
# service = ChromeService(executable_path=f"{path.join(path.dirname(sys.executable), 'chromedriver.exe')}")
driver = webdriver.Chrome(options=options, service=service)

driver.get("https://www.baidu.com")
print(driver.title)
