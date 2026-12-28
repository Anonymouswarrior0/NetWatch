from flask import Flask, render_template
from monitor import check_devices
from database import init_database, save_results, get_history, get_uptime

app = Flask(__name__)

init_database()

@app.route("/")
def dashboard():
    devices = check_devices()
    save_results(devices)

    return render_template(
        "index.html",
        devices=devices,
        history=get_history(),
        uptime=get_uptime()
    )

if __name__ == "__main__":
    app.run(port=5001)