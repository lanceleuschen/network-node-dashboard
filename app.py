import socket
import platform
import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    info = {
        'hostname': socket.gethostname(),
        'ip': socket.gethostbyname(socket.gethostname()),
        'os': platform.system(),
        'os_version': platform.version(),
        'machine': platform.machine(),
        'python_version': platform.python_version(),
        'container': os.environ.get('CONTAINER_NAME', 'local')
    }
    return render_template('index.html', info=info)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
