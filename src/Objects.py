"""
Objects (classes)
"""

import os
from dotenv import load_dotenv

load_dotenv()

id_client = os.getenv('ID_CLIENT')
client_secret = os.getenv('CLIENT_SECRET')

print(f"the id_client is: {id_client} and the client_secret = {client_secret}")

class SpotifyCLIENT():

    def __init__(self, id_client, client_secret):
        self.id_client = id_client
        self.client_secret = client_secret
    
    def get_top_artists(self, json_top_artists, limit):
        self.json_top_artists = json_top_artists
        self.limit = limit

    def get_top_tracks(self, json_top_tracks, limit):
        self.json_top_tracks = json_top_tracks
        self.limit = limit
    
