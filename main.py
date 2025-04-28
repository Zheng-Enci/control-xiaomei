import time
import threading
from flask import Flask, render_template, request, jsonify, Response
from flask_cors import CORS
import numpy as np
import cv2
class SpeedAndTurn:
    def __init__(self):
        self.speed = 0
        self.turn = 0
        self.last_change_time = time.time()

        def stop_car():
            while time.time() - self.last_change_time > 1:
                self.speed = 0
                self.turn = 0

        threading.Thread(target = stop_car).start()

    def set_speed_and_turn(self, speed: float, turn: float) -> None:
        speed = min(speed, 0.4)
        speed = max(speed, -0.4)

        turn = min(turn, 1.0)
        turn = max(turn, -1.0)

        self.speed = speed
        self.turn = turn
        self.last_change_time = time.time()

    def get_speed_and_turn(self):
        return self.speed, self.turn

current_frame = None
current_frame_num = 0

def main():
    speed_and_turn = SpeedAndTurn()

    app = Flask(__name__)
    CORS(app)

    
    @app.route('/get_control_car_page', methods = ['GET'])
    def get_control_car_page():
        return render_template('ControlCarPage.htm', domain_name = 'http://10.0.48.167:1357')

    @app.route('/set_speed_and_turn', methods = ['POST'])
    def set_speed_and_turn():
        speed = request.form.get('speed')
        if speed is None or speed == '':
            return jsonify({'TF': 'F', 'message': 'Speed should be a number between -0.4 and 0.4'})
        try:
            speed = float(speed)
        except Exception as e:
            return jsonify({'TF': 'F', 'message': str(e)})

        if speed < -0.4 or speed > 0.4:
            return jsonify({'TF': 'F', 'message': 'Speed should be a number between -0.4 and 0.4'})

        turn = request.form.get('turn')
        if turn is None or turn == '':
            return jsonify({'TF': 'F', 'message': 'Turn should be a number between -1.0 and 1.0'})
        try:
            turn = float(turn)
        except Exception as e:
            return jsonify({'TF': 'F', 'message': str(e)})

        if turn < -1.0 or turn > 1.0:
            return jsonify({'TF': 'F', 'message': 'Turn should be a number between -1.0 and 1.0'})

        speed_and_turn.set_speed_and_turn(speed, turn)
        return jsonify({'TF': 'T', 'message': 'Speed and turn set successfully'})

    @app.route('/get_speed_and_turn', methods = ['GET'])
    def get_speed_and_turn():
        speed, turn = speed_and_turn.get_speed_and_turn()
        return jsonify({'speed': speed, 'turn': turn})
    
    @app.route('/update_frame', methods = ['POST'])
    def update_frame():
        global current_frame_num
        num = request.args.get('num', type = int)
        if num <= current_frame_num:
            return jsonify()
        current_frame_num = num
        
        global current_frame
        data = np.frombuffer(request.data, dtype = np.uint8)
        current_frame = cv2.imdecode(data, cv2.IMREAD_COLOR)
        return jsonify()
    
    @app.route('/get_frame', methods = ['GET'])
    def get_frame():
        def generate():
            global current_frame
            while True:
                if current_frame is not None:
                    _, jpeg = cv2.imencode('.jpg', current_frame)
                    yield (
                        b'--frame\r\n'
                        b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n'
                    )
                else:
                    time.sleep(0.1)
        return Response(
            generate(), 
            mimetype = 'multipart/x-mixed-replace; boundary=frame'
        ) 
    
    app.run(host = '0.0.0.0', port = 1357, debug = True, threaded = True)

if __name__ == '__main__':
    main()
