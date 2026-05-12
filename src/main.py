"""
main file
"""

import os
from Objects import SpotifyCLIENT
from dotenv import load_dotenv
from FilesSaver import FileStream
from OSstreaming import OSstream

load_dotenv

id_client = os.getenv('ID_CLIENT')
client_secret = os.getenv('CLIENT_SECRET')
limit = os.getenv('LIMIT')
uri = os.getenv('URI')

print(f"id: {id_client}")
print(f"secret client: {client_secret}")
print(f"uri: {uri}")

print("ready...")

def main():
    """
    main
    """

    diccionario = {
        "nombre" : "Axel Ivan",
        "apellido" : "Verastegui Patino",
        "edad" : 19,
        "amigos" : ["Farouk", "Alyson", "Jaime", "Tavo", "Luis"],
        "padres" : {
                "padre" : {
                    "nombre" : "Milton"
                },
                "madre" : {
                    "nombre" : "Veronica"
                }
            }
    }

    spotify_client = SpotifyCLIENT(id_client, client_secret, uri)
    controller = FileStream()
    operative = OSstream()

    topArtistsJSON = spotify_client.getTopArtistsJSON(2)
    topTracksJSON = spotify_client.getTopTracksJSON(2)

    controller.saveJSONFile(topArtistsJSON, "topArtistsJSON")
    controller.saveTopArtists(topArtistsJSON)

    controller.saveJSONFile(topTracksJSON, "topTracksJSON")

    controller.saveArtistsIDs(topArtistsJSON)
    controller.saveArtistsGenres(topArtistsJSON)

    operative.createROOT("JSONs")
    operative.createBRANCHS("JSONs")


    listaIDs = controller.getIDsList()

    if len(listaIDs) > 0:
        jsonArtist = spotify_client.getArtistJSON(listaIDs[0])
        jsonTopArtist = spotify_client.getArtistTopTracksJSON(listaIDs[0])

        controller.saveArtistJSON(jsonArtist)
        controller.saveTopTracksArtist(jsonTopArtist)

if __name__ == "__main__":
    main()