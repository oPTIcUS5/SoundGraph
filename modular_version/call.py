"""
Calling functions
"""

from colorama import Fore, Style
import old_modules
import numpy as np
import time

CLIENT_ID = "4813894e4d124577bee43438a4aacab2"
CLIENT_SECRET = "19dda6db13d945a2996fdb32f0f4b5f7"
URI = "http://127.0.0.1:8888/callback"
LIMIT = 7

def main():

    print(Fore.LIGHTYELLOW_EX + "\ngetting the json of your top tracks" + Style.RESET_ALL)

    results_tracks = old_modules.get_json_top_songs(CLIENT_ID, CLIENT_SECRET,URI, LIMIT) #obteniendo el JSON top SONGS

    time.sleep(1.5) #espera de 1 segundo y medio

    old_modules.save_json_top_songs(results_tracks) #guardar el json
    print("json top songs saved")



    print(Fore.LIGHTYELLOW_EX + "\ngetting json of your top artists" + Style.RESET_ALL)

    results_artists = old_modules.get_json_top_artists(CLIENT_ID, CLIENT_SECRET, URI, LIMIT) #obtener el json top artists

    time.sleep(1.5)

    old_modules.save_json_artists(results_artists)
    print("json top artists saved") #guardando el json top artists

    print(Fore.CYAN + "saving your top songs, as file .txt" + Style.RESET_ALL)
    old_modules.save_top_songs_file(results_tracks)
    time.sleep(2)
    print(Fore.GREEN + "Saved file" + Style.RESET_ALL)


if __name__ == "__main__":
    main()