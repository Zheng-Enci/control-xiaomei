import threading
import cv2
import requests
# 打开摄像头（0表示默认摄像头）
cap = cv2.VideoCapture(0)
fps = cap.get(cv2.CAP_PROP_FPS)
print(fps)
# 检查摄像头是否成功打开
if not cap.isOpened():
    print("无法打开摄像头")
    exit()

def update_frame(jpeg_bytes: bytes, num: int) -> None:
    try:
        requests.post(
            'http://10.0.48.167:1357/update_frame',
            data = jpeg_bytes,
            headers = {'Content-Type': 'image/jpeg'},
            params = {'num': num}
        )
    except Exception as e:
        print(f'请求失败，错误信息：{e}')
num = 1

while True:
    # 逐帧捕获
    ret, frame = cap.read()

    # 如果正确读取帧，ret为True
    if not ret:
        print("无法获取画面")
        break
    
    height, width = frame.shape[:2]
    scale = max(height, width) / 256

    frame  = cv2.resize(frame, (int(height / scale), int(width / scale)))
    _, jpeg = cv2.imencode('.jpg', frame)

    threading.Thread(target = update_frame, args=(jpeg.tobytes(), num)).start()
    num += 1
    
cap.release()
cv2.destroyAllWindows()
