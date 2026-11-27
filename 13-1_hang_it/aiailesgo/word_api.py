import os
import pprint
import requests
from dotenv import load_dotenv
import random

BASE_DICTIONARY_API = "https://api.dictionaryapi.dev/api/v2/entries/en/"
BASE_WORD_API = "https://random-words-api.kushcreates.com/api"

def get_word(category="none", words=-1, firstletter="none"):
    try:
        additives = []

        if category != "none":
            additives.append("category=" + category)
        if words != -1: 
            additives.append("length=" + str(words))
        if firstletter != "none":
            additives.append("firstletter=" + firstletter)

        url = BASE_WORD_API
        url += "?language=en"
        if len(additives) > 0:
            url += "&"
            url += "&".join(additives)
        print(url)
        response = requests.get(url, timeout=10)
        data = response.json()
        # print(data)
        if data != None:
            random.shuffle(data)
            # print(data[0])
            return data[0]
        # if len(data) > 0:
        #     return data[random.randint(0, len(data) - 1)]
        # print(type(data))
        # pprint.pprint(data)

    except Exception as e:
        print(e)
        raise

def get_rest_api_data():
    url = "https://rest-api-test-self.vercel.app/api/4"
    response = requests.get(url, timeout=10)
    data = response.json()
    # print(data)
    return data['posts']