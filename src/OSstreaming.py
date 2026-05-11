"""
OS streaming
"""

import os
import shutil
from colorama import Fore, Style

class OSstream:
    def __init__(self):
        pass
    
    def createROOT(self, destinyDIR="JSONs"):
        
        if not os.path.exists(destinyDIR):
            os.mkdir(destinyDIR)
            print(Fore.LIGHTMAGENTA_EX + f"dir: {destinyDIR} created..." + Style.RESET_ALL)
        else:
            print(f"existent dir: {destinyDIR}")

    
    def createBRANCHS(self, rootDir):
        
        root = rootDir
        topsBranch = "TOPs"
        textsBranch = "TEXTS"

        rute = os.path.join(root, topsBranch)

        if not os.path.isdir(rute):
            os.mkdir(rute)
            print(f"branch dir: {topsBranch} created")
        else:
            print(f"brach dir: {topsBranch} exists...")

        
        rute = os.path.join(root, textsBranch)

        if not os.path.isdir(rute):
            os.mkdir(rute)
            print(f"branch dir: {textsBranch} created")
        else:
            print(f"brach dir: {topsBranch} exists...")
        
        del root
        del topsBranch
        del textsBranch
        del rute

