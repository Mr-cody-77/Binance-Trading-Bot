from binance.client import Client
from dotenv import load_dotenv

import os


# Load variables from .env file
load_dotenv()


# Read API credentials
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("SECRET_KEY")


# Create Binance client
client = Client(API_KEY, API_SECRET)


# Set Futures Testnet URL
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"