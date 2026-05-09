"""
Saver files
"""

import json
from colorama import Fore, Style

class FileStream:

    def __init__(self):
        pass
    

    def saveJSONFile(self, json_file, name_file):
        """
        json_file --> file
        name_file --> name
        """

        with open(f"{name_file}.json", "w", encoding="UTF-8") as file:
            json_results = json.dumps(json_file, indent=4, ensure_ascii=True)
            file.write(json_results)

            print(Fore.LIGHTGREEN_EX + f"File {name_file} saved succesfully..." + Style.RESET_ALL)


    def saveTopArtists(self, jsonArtists):
        """
        jsonArtsts --> json
        """

        with open("top Artists.txt", "w", encoding="UTF-8") as file:
            for item in jsonArtists['items']:
                print(item['name'])
                file.write(f"{item['name']}\n")
            
            print("saved txt")

