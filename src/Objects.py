"""
Objects (classes)
"""

import os
from dotenv import load_dotenv

load_dotenv()

id_client = os.getenv('ID_CLIENT')
client_secret = os.getenv('CLIENT_SECRET')

print(f"the id_client is: {id_client} and the client_secret = {client_secret}")
