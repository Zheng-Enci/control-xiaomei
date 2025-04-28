import os
import threading
import rclpy
from geometry_msgs.msg import Twist
from rclpy.qos import QoSProfile
import requests
import time
rclpy.init()
node = rclpy.create_node('teleop_keyboard')
qos = QoSProfile(depth = 10)
pub = node.create_publisher(Twist, 'cmd_vel', qos)

threading.Thread(target=os.system, args=('ros2 launch turn_on_wheeltec_robot turn_on_wheeltec_robot.launch.py',)).start()
url = 'https://10761plpv3406.vicp.fun/get_speed_and_turn'

while True:
    try:
        response = requests.get(url)
      
        data = response.json()
        speed = float(data['speed'])
        turn = float(data['turn'])
        print(f'线速度: {speed}, 角速度: {turn}')
        twist = Twist()
        twist.linear.x = speed
        twist.angular.z = turn
        pub.publish(twist)
       
    except Exception as e:
        print(f'请求失败，错误信息：{e}')
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        pub.publish(twist)