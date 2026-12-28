from flask import Flask, render_template
from monitor import check_devices
from database import init_database, save_results, get_history

app = Flask(__name__)

init_database()

@app.route("/")
def home():
    devices = check_devices()
    save_results(devices)
    history = get_history()

    return render_template(
        "index.html",
        devices=devices,
        history=history
    )

if __name__ == "__main__":
    app.run(port=5001)