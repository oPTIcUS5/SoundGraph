"""
Starting
"""

import json
import os
import shutil
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from spotipy.oauth2 import SpotifyClientCredentials
import matplotlib.pyplot as plt
import numpy as np
from colorama import Fore, Style


#json functions
def get_json_top_songs(f_client_id, f_client_secret, f_uri, f_limit):
    """
    to get the top songs, returns a json object
    note: top = 7
    """
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=f_client_id,
        client_secret=f_client_secret,
        redirect_uri=f_uri,
        scope="user-top-read"
    ))

    results_tracks = sp.current_user_top_tracks(limit=f_limit)

    return results_tracks

def get_json_top_artists(f_client_id, f_client_secret, f_uri, f_limit):
    """
    to get the top artists listened by the user
    """
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=f_client_id,
        client_secret=f_client_secret,
        redirect_uri=f_uri,
        scope="user-top-read"
    ))

    results_artists = sp.current_user_top_artists(limit=f_limit)

    return results_artists


#files save
def save_json_top_songs(results_tracks):
    """
    save the json of the songs obteined by the function "get_json_top_songs"
    """
    
    fo = open("JSON tracks.json", "w", encoding="UTF-8")
    json_results = json.dumps(results_tracks, indent=4, ensure_ascii=False)
    fo.write(json_results)
    

def save_top_songs_file(result_tracks):
    """
    Guardar en un archivo las canciones mas escuchadas
    recopiladas por el JSON tracks
    """

    file = "Top 7 tracks.txt"

    try:
        fo = open(file, "w", encoding="UTF-8")
        try:
            for idx, item in enumerate(result_tracks['items']):
                fo.write(f"{idx + 1}. {item['name']} - {item['artists'][0]['name']}\n")
            print(Fore.GREEN + f"Info tracks succesfully saved as: {file}" + Style.RESET_ALL)
        except FileNotFoundError:
            print(Fore.RED + "Imposible write" + Style.RESET_ALL)
    except FileNotFoundError:
        print(Fore.RED + "File not found" + Style.RESET_ALL)
    finally:
        fo.close()

    print(Fore.CYAN + f"Content of: {file}" + Style.RESET_ALL)

    try:
        fo = open(file, "r", encoding="UTF-8")
        try:
            lines = fo.read()
            print(Fore.MAGENTA + "TOP 10 Tracks: " + Style.RESET_ALL)
            print(Fore.MAGENTA + lines + Style.RESET_ALL)
        except FileNotFoundError:
            print(Fore.RED + "Imposible read" + Style.RESET_ALL)
    except FileNotFoundError:
        print(Fore.RED + "File not found" + Style.RESET_ALL)
    finally:
        fo.close()




def save_json_artists(results_artists):
    """
    Escribir y leer los artistas (top 7)
    """

    json_results = json.dumps(results_artists, indent=4, ensure_ascii=False)

    file_name = "JSON artists.json"

    try:
        fo = open(file_name, "w", encoding="UTF-8")
        try:
            fo.write(json_results)
            print(Fore.LIGHTCYAN_EX + f"Info artists saved as: {file_name}" + Style.RESET_ALL)
        except FileNotFoundError:
            print("File not posible write")
    except FileNotFoundError:
        print("File imposible open")
    finally:
        fo.close()

def save_top_artists_file(artists):
    """
    Guardar en un archivo los 7 artistas
    """
    artist_list = []

    for artist in artists["items"]:
        artist_list.append(artist["name"])

    try:
        fo = open("Top 7 artists.txt", "w", encoding="UTF-8")
        try:
            for i,artist in enumerate(artist_list, 1):
                fo.write(f"{i}. {artist}\n")
        except FileNotFoundError:
            print("Fatala error")
    except FileNotFoundError:
        print("Fatala error")
    finally:
        fo.close()

def tracks_ids(results_tracks):
    """
    Get ids about the top tracks
    """

    ids_tracks = list()

    for track in results_tracks['items']:
        ids_tracks.append(track['id'])
    
    for i, track in enumerate(ids_tracks, 1):
        print(Fore.LIGHTYELLOW_EX + f"{i}, {track}" + Style.RESET_ALL)

    return ids_tracks

def info_tracks_ids(f_client_id, f_client_secret, f_uri, ids_tracks):
    """
    Get info about the tracks most listened
    """

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=f_client_id,
        client_secret=f_client_secret,
        redirect_uri=f_uri,
        scope="user-top-read"
    ))

    for i,track_id in enumerate(ids_tracks, 1):
        track_info = sp.track(track_id)

        json_track_info = json.dumps(track_info, indent=4, ensure_ascii=False)

        fo = open(f"track_json{i}.txt", "w", encoding="UTF-8")
        fo.write(json_track_info)
        fo.close()
    
def meter_archivos():
    carpeta_destino = "Tracks movidos"

    if not os.path.exists(carpeta_destino):
        os.mkdir(carpeta_destino)
        print(Fore.LIGHTWHITE_EX + f"Se ha creado la carpeta {carpeta_destino}" + Style.RESET_ALL)
    else:
        print(f"\nCarpeta destino {carpeta_destino} ya existente")
        print(Fore.LIGHTCYAN_EX + "Se procedera a actualizar los archivos de la carpeta..." + Style.RESET_ALL)
        print(Fore.RED + "Esto hara que se eliminen los archivos ya existentes..." + Style.RESET_ALL)

        for file in os.listdir(carpeta_destino):
            ruta = os.path.join(carpeta_destino, file)

            if os.path.isfile(ruta):
                os.remove(ruta)

                print(Fore.LIGHTMAGENTA_EX + f"Archivo {ruta} removido para proceder a actualizar" + Style.RESET_ALL)
    
    for archivo in os.listdir():
        if os.path.isfile(archivo) and archivo.lower().startswith("track"):
            shutil.move(archivo, os.path.join(carpeta_destino, archivo))
    
    print(f"Archivos tracks, movidos a la carpete: {carpeta_destino}")


def eliminar_antiguos_tracks():
    """
    ELIMINAR LOS ARCHVIOS DE LOS JSON TRACKS
    QUE YA HAN SIDO MOVIDOS A LA CARPETAS
    """

    for archivo in os.listdir():
        if os.path.isfile(archivo) and archivo.lower().startswith("track"):
            os.remove(archivo)

def get_top_artists_id(result_artist):
    """
    Get the ID of the top 10
    artist
    """

    id_artists_list = []

    for item in result_artist['items']:
        id_artists_list.append(item['id'])
    
    for i, artist_id in enumerate(id_artists_list, 1):
        print(f"{i} - {artist_id}")

    return id_artists_list

def txt_top_artists_id(id_artists_lits):
    """
    Escribir en un txt los ids de los artistas mas escuchados
    """

    fo = open("ids-artists-most-listened.txt", "w", encoding="UTF-8")
    for i, id in enumerate(id_artists_lits, 1):
        fo.write(f"{i}. {id}\n")
    fo.close()

    fo = open("ids-artists-most-listened.txt", "r", encoding="UTF-8")
    fo.read()
    fo.close()


def get_popularity(results_tracks):
    """
    Get the popularity number of the top 10
    tracks
    """

    popularity_list = list()

    for popularity_index in results_tracks["items"]:
        popularity_list.append(popularity_index["popularity"])
    
    for i,thing in enumerate(popularity_list, 1):
        print(Fore.LIGHTYELLOW_EX + f"{i}. {thing}" + Style.RESET_ALL)

    return popularity_list

def generate_graph_of_popularity(popularity_list):
    """
    Generate a graph of bars of the popularity of top 10 artists
    """

    xsongs = np.array(["1", "2", "3", "4", "5", "6", "7"])
    ypopularity_songs = np.array(popularity_list)

    plt.bar(xsongs, ypopularity_songs)
    plt.show()
    


def get_genres_most_listened(results_arstists):
    """
    Obtener los generos mas escuchados segun los artistsas
    """

    genres_list = list()

    for genre in results_arstists['items']:
        for element in genre['genres']:
            genres_list.append(element)
    
    for i, genre in enumerate(genres_list, 1):
        print(Fore.GREEN + f"{i}. {genre}" + Style.RESET_ALL)

    return genres_list

# funcion de ejemplo
def obtener_mejores_pistas_de_artista(f_client_id, f_client_secret, artist_id, market="MX"):

    auth_manager = SpotifyClientCredentials(
        client_id=f_client_id,
        client_secret=f_client_secret
    )

    sp = spotipy.Spotify(auth_manager=auth_manager)

    results_top_artist_tracks = sp.artist_top_tracks(artist_id, country=market)

    return results_top_artist_tracks

def save_json_artist_top_tracks(results_top_artist_tracks):
    """
    Guardar en un archivo el JSON de las mejores pistas
    de un artista
    """

    json_results = json.dumps(results_top_artist_tracks, indent=4, ensure_ascii=False)

    file_name = "JSON top artist tracks.txt"

    with open(file_name, "w", encoding="UTF-8") as fo:
        fo.write(json_results)
        print(Fore.LIGHTCYAN_EX + f"Info artist top tracks saved as: {file_name}" + Style.RESET_ALL)

def save_txt_artist_top_tracks(results_top_artist_track):
    """
    guardar en un txt las canciones mas es
    """
