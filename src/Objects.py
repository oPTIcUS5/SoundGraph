"""
Objects (classes)
"""

import os
from dotenv import load_dotenv

#new importations
import json
import shutil
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from spotipy.oauth2 import SpotifyClientCredentials
import matplotlib.pyplot as plt
import numpy as np
from colorama import Fore, Style

load_dotenv()

class SpotifyCLIENT():

    def __init__(self, id_client, secret_client, uri):
        self.id_client = id_client
        self.client_secret = secret_client
        self.uri = uri

    # user methods    
    def getTopArtistsJSON(self, limit=7):
        """
        Function that returns a JSON
        """

        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=self.id_client,
            client_secret=self.client_secret,
            redirect_uri=self.uri,
            scope="user-top-read"
        ))

        results_artists = sp.current_user_top_artists(limit=limit)

        return results_artists
    
    
    def getTopTracksJSON(self, limit=7):
        """"
        returns the top-tracks-JSON
        """

        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=self.id_client,
            client_secret=self.client_secret,
            redirect_uri=self.uri,
            scope="user-top-read"
        ))

        results_tracks = sp.current_user_top_tracks(limit=limit)

        return results_tracks
    

    # public methods
    def getArtistJSON(self, artistID):
        """
        artist ID --> id from the artists
        """

        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=self.id_client,
            client_secret=self.client_secret,
            redirect_uri=self.uri,
        ))

        artistJSON = sp.artist(artistID)
        return artistJSON
    

    def getArtistTopTracksJSON(self, artistID):
        """
        artist ID --> id from the artists
        """

        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=self.id_client,
            client_secret=self.client_secret,
            redirect_uri=self.uri,
        ))

        artistJSON = sp.artist_top_tracks(artistID, "US")

        return artistJSON        
