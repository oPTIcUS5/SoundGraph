"""
Our server
"""

from flask import Flask, jsonify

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

# example
@app.route("/api/example", methods=['GET'])
def example():

    data = {
        "name": "SoundGraph",
        "version": "0.1.0",
        "status": "online"
    }

    return jsonify(data), 200

@app.route("/api/artist/<artist_id>")
def get_artist(artist_id):

    return jsonify({
        "requested_artist": artist_id
    })

if __name__ == "__main__":
    app.run()
