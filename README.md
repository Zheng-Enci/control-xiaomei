# control-xiaomei

小美机器人远程控制系统：用手机网页遥控小车底盘，同时把手机或电脑摄像头的画面实时推送到控制页。

## 功能

- **网页遥控**：移动端横屏控制页，支持速度与转向摇杆
- **速度控制接口**：提供设置 / 查询速度与转向的 HTTP 接口，带 1 秒无操作自动停车
- **实时画面**：摄像头端上传 JPEG 帧，网页端通过 MJPEG 流查看
- **ROS2 底盘驱动**：读取控制指令并发布到 `cmd_vel`，驱动轮式机器人底盘

## 目录结构

| 文件 | 说明 |
|------|------|
| `main.py` | Flask 服务，默认监听 `0.0.0.0:1357`，提供控制页、速度接口和画面推流接口 |
| `templates/ControlCarPage.htm` | 移动端横屏遥控页面 |
| `open_xiao_mei_eyes.py` | 摄像头采集端，读取本地摄像头并上传压缩后的画面帧 |
| `打开小美底盘控制.py` | ROS2 节点，订阅控制接口并发布 `cmd_vel` 驱动底盘 |
| `setup.py` | 依赖安装脚本 |

## 快速开始

1. 安装依赖：

   ```bash
   python setup.py
   ```

   或手动安装：

   ```bash
   pip install flask flask-cors opencv-python numpy requests
   ```

2. 启动控制服务：

   ```bash
   python main.py
   ```

3. 浏览器打开控制页：

   ```
   http://<服务端IP>:1357/get_control_car_page
   ```

4. 启动摄像头端（按需修改脚本里的服务端地址）：

   ```bash
   python open_xiao_mei_eyes.py
   ```

5. 在 ROS2 环境中启动底盘驱动节点：

   ```bash
   python 打开小美底盘控制.py
   ```

   该脚本依赖 ROS2 以及 `turn_on_wheeltec_robot` 功能包。

## 注意事项

- 脚本里的控制服务地址（`10.0.48.167:1357`、`10761plpv3406.vicp.fun`）为开发环境示例，部署前请改成实际地址。
- 控制接口未做身份认证，建议只在局域网内使用。
