# Package      Version
# ------------ -------
# blinker      1.9.0
# click        8.1.8
# Flask        3.1.0
# flask-cors   5.0.1
# itsdangerous 2.2.0
# Jinja2       3.1.6
# MarkupSafe   3.0.2
# pip          25.0
# setuptools   75.8.0
# Werkzeug     3.1.3
# wheel        0.45.1

import subprocess
import sys
import os

def install_package(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def main():
    print("开始安装依赖...")
    
    # 检查是否有requirements.txt文件
    if os.path.exists('requirements.txt'):
        print("从requirements.txt安装依赖")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    else:
        # 单独安装每个包
        packages = [
            "flask>=2.0.0",
            "flask-cors>=3.0.10",
            "opencv-python>=4.5.0",
            "numpy>=1.19.0",
            "requests>=2.25.0",
            "gevent>=21.12.0",
            "gevent-websocket>=0.10.1"
        ]
        
        for package in packages:
            try:
                print(f"安装 {package}...")
                install_package(package)
            except Exception as e:
                print(f"警告：安装 {package} 失败: {str(e)}")
    
    print("依赖安装完成！")

if __name__ == "__main__":
    main()