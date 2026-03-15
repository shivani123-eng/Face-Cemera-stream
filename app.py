from flask import Flask, render_template, Response
import os
import random
import time

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/fake_feed')
def fake_feed():
    def generate():
        while True:
            filename = random.choice(os.listdir('static'))
            image_path = os.path.join('static', filename)
            with open(image_path, 'rb') as f:
                image_data = f.read()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + image_data + b'\r\n')
            time.sleep(1)
    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
