"""
Our server
"""

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to SoundGraph!!"

@app.route("/artists", methods=['GET'])
def get_artists():
    return "Here are your top artists"

@app.route("/tracks", methods=['GET'])
def get_tracks():
    return "Here are your top tracks"

@app.route("/graph", methods=['GET'])
def view_graph():
    return "Here is your ghraph"

if __name__ == "__main__":
    app.run()
