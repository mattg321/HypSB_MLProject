import requests
import json
import pandas as pd
from pprint import pprint

# Load API key from JSON file
def get_api():
    with open('API_KEY.json') as f:
        data = json.load(f)
        API_KEY = data['API_KEY']
    return API_KEY

# Call info
def get_info(call):
    r = requests.get(call)
    return r.json()

