"""
Saver files
"""

import json
from colorama import Fore, Style
from Objects import SpotifyCLIENT

class FileStream:

    def __init__(self):
        pass
    

    def saveJSONFile(self, json_file, name_file):
        """
        FUNCTION TO SAVE JSON files
        json_file --> file
        name_file --> name
        """

        with open(f"{name_file}.json", "w", encoding="UTF-8") as file:
            json_results = json.dumps(json_file, indent=4, ensure_ascii=True)
            file.write(json_results)

            print(Fore.LIGHTGREEN_EX + f"\nFile {name_file} saved succesfully..." + Style.RESET_ALL)



    def saveTopArtists(self, jsonArtists):
        """
        jsonArtsts --> json
        """

        artist_list = []

        for item in jsonArtists['items']:
            artist_list.append(item['name'])

        with open("top Artists.txt", "w", encoding="UTF-8") as file:

            for i, artist in enumerate(artist_list, 1):
                file.write(f"{i} = {artist}\n")
            
            print(Fore.CYAN + "saved txt" + Style.RESET_ALL)

        del artist_list #to save memory

    def saveArtistsIDs(self, jsonArtist, name_file="ID_ARTISTS.json"):
        """
        jsonArtist--> json file
        name_file --> custom predifined
        """

        artistIDs = {}

        print(Fore.LIGHTYELLOW_EX + "calling method saveArtistsIDs..." + Style.RESET_ALL)

        for artist in jsonArtist['items']:
            artistIDs[artist['name']] = artist['id']

        jsonIDs = json.dumps(artistIDs, indent=4, ensure_ascii=True)

        with open(name_file, "w", encoding="UTF-8") as file:
            file.write(jsonIDs)

    def saveArtistsGenres(self, jsonArtist, name_file="artistsGenres.json"):
        """
        jsonArtist --> json
        funtion to save the genres
        """

        artistsGenres = {}

        for artist in jsonArtist['items']:
            artistsGenres[artist['name']] = artist['genres']

        jsonArtistsGenres = json.dumps(artistsGenres, indent=4, ensure_ascii=True)
        
        with open(name_file, "w", encoding="UTF-8") as file:

            file.write(jsonArtistsGenres)

            print(Fore.GREEN + f"json: {name_file} saved..." + Style.RESET_ALL)

    
    def getIDsList(self):
        """
        artistsIDS --> dict: key(name) : value(id)
        """

        ids = []

        try:
            with open("ID_ARTISTS.json", "r", encoding="UTF-8") as archivo:
                jsonIDS = json.load(archivo)
            
            for value in jsonIDS.values():
                ids.append(value)
            
        except FileNotFoundError:
            print("archivo inexistente")
        
        finally:
            return ids
    

    def saveArtistJSON(self, jsonArtist):
        """
        ids_list --> list
        """

        with open("Top Artist.json", "w", encoding="UTF-8") as file:
            jsonString = json.dumps(jsonArtist, indent=4, ensure_ascii=True)

            file.write(jsonString)

            print("Top Artist.json saved...")

    def saveTopTracksArtist(self, jsonArtist):
        """
        jsonArtist --> json
        """

        with open("Top Tracks Artist.json", "w", encoding="UTF-8") as file:
            jsonString = json.dumps(jsonArtist, indent=4, ensure_ascii=True)

            file.write(jsonString)

            print("Top Tracks Artist.json saved...")
    

    def saveTopTracks(self, jsonTopTracks, name_file="top tracks"):
        """
        jsonTopTracks --> user top tracks
        """

        artistsList = []

        for item in jsonTopTracks['items']:
            artistsList.append(item['name'])

        with open(f"{name_file}.txt", "w", encoding="UTF-8") as archivo:
            for i, artist in enumerate(artistsList, 1):
                archivo.write(f"{i}. {artist}\n")
            
        print(f"{name_file} saved...")
