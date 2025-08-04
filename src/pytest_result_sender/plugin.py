from datetime import datetime


def pytest_configure():
    # 配置加载完毕后执行； 测试用例执行前执行
    print(f"{datetime.now()} pytest开始执行了...")


def pytest_unconfigure():
    # 配置卸载完毕后执行； 测试用例执行后执行
    print(f"{datetime.now()} pytest执行完毕了...")
