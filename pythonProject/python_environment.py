import sys
import os


def is_virtual_environment() -> (bool, str):
    """
    判断当前Python环境是否为虚拟环境，区分系统环境/虚拟环境
    :return: 元组(是否是虚拟环境, 环境类型说明)
    """
    # 核心1：获取当前Python解释器路径和环境根目录（标准化路径，兼容跨平台）
    current_exec = os.path.normpath(sys.executable)  # 当前Python解释器绝对路径
    current_prefix = os.path.normpath(sys.prefix)    # 当前Python环境根目录
    # 核心2：系统Python的根目录（sys.base_prefix是系统Python的原始根目录，不受虚拟环境影响）
    system_prefix = os.path.normpath(sys.base_prefix)

    # 关键判断：虚拟环境的sys.prefix 和 系统的sys.base_prefix 一定不一致
    if current_prefix != system_prefix:
        # 进一步判断虚拟环境类型
        if any(kw in current_prefix for kw in ("venv", ".venv", "env")):
            return True, f"常规虚拟环境(venv/virtualenv)，环境路径：{current_prefix},解释器路径：{current_exec}"
        elif "envs" in current_prefix:
            return True, f"Conda虚拟环境，环境路径：{current_prefix},解释器路径：{current_exec}"
        else:
            return True, f"自定义虚拟环境，环境路径：{current_prefix},解释器路径：{current_exec}"
    else:
        return False, f"系统本地Python环境，环境路径：{current_prefix}，解释器路径：{current_exec}"


# 测试运行
if __name__ == "__main__":
    is_venv, env_info = is_virtual_environment()
    print(f"是否为虚拟环境项目：{is_venv}")
    print(f"环境详细信息：{env_info}")
    '''
    2种方案：
    1-根据环境来指定驱动路径，这种方式需要将驱动分别放在系统和虚拟下
    2-根据系统Python的原始根目录，来拼接固定的驱动路径。这种则只需将驱动放在系统下
        path.join(sys.base_prefix, 'Scripts', 'chromedriver.exe')
    '''
