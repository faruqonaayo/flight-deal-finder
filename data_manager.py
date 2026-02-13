import requests
import os

from requests import HTTPError

SHEETY_URL = "https://api.sheety.co/08b06052580214a4751cc022960b9f04/flightDeals/prices"

SHEETY_HEADERS = {
    "Authorization": f"Basic {os.getenv("sheety_token")}",
}

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.records = []
        self.get_sheet_data()

    def get_sheet_data(self):
        """
        This function is used to get google sheet data from Sheety API
        :return:
        """
        try:
            response = requests.get(url=SHEETY_URL, headers=SHEETY_HEADERS)
            response.raise_for_status()
            data = response.json()
            self.records = data["prices"]
        except HTTPError as err:
            print("There was an error getting data")
            print(err)
        except KeyError as err:
            print("There was an error getting data with a particular key")
            print(err)




    def update_iata(self, index, update):
        try:
            self.records[index] = update
            update_url = SHEETY_URL + f"/{update["id"]}"

            update_data = {"price": update}

            response = requests.put(url=update_url, headers=SHEETY_HEADERS, json=update_data)
            response.raise_for_status()
        except HTTPError as err:
            print("There was an error getting data")
