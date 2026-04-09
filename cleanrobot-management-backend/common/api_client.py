"""
文件名：api_client.py
作者：是我
作用：封装requests请求方法，对requests请求方法的二次封装
"""
import requests
from pprint import pprint


class ApiClient:
    def __init__(self, method, url, params=None, data=None, json=None, headers=None):
        """
        封装requests请求方式，对method进行判断，发起对应的请求
        :param method: 请求方式，当前仅支持get/post
        :param url: 请求地址，必传参数
        :param params: get请求的参数
        :param data: post请求，表单格式的参数
        :param json: post请求，json格式的参数
        :param headers: 请求头，携带数据
        """
        if method.lower() in ["get", "post"]:
            self.res = requests.request(method.lower(), url, params=params, data=data, json=json, headers=headers)
        else:
            self.res = None

    # 返回请求响应对象的具体响应信息
    def resp(self):
        result = {}
        if self.res is not None:
            try:
                result["res_body"] = self.res.json()  # json格式返回值
            except:
                self.res.encoding = 'utf-8'
                result["res_body"] = self.res.text  # 查看文本格式的响应数据
            result["status_code"] = self.res.status_code  # 状态码
            result["req_url"] = self.res.request.url  # 请求地址
            result["req_body"] = self.res.request.body  # 请求体
            result["req_headers"] = self.res.request.headers  # 请求头
            result["res_headers"] = self.res.headers  # 响应头
            result["res_time"] = self.res.elapsed.microseconds // 1000  # 响应时间
        return result


if __name__ == '__main__':
    test_data = {'eid': 9}
    ac = ApiClient('get', "http://127.0.0.1:8000/api/get_event_list/", params=test_data)
    pprint(ac.resp())
