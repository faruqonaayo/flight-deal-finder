import requests
import os

from requests import HTTPError

SHEETY_URL = "https://api.sheety.co/08b06052580214a4751cc022960b9f04/flightDeals"

SHEETY_HEADERS = {
    "Authorization": f"Basic {os.getenv("sheety_token")}",
}

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.price_records = []
        self.user_records = []
        self.get_sheet_data()

    def get_sheet_data(self):
        """
        This function is used to get google sheet data from Sheety API
        :return:
        """
        try:
            prices_response = requests.get(url=SHEETY_URL+"/prices", headers=SHEETY_HEADERS)
            prices_response.raise_for_status()
            prices_data = prices_response.json()
            print(prices_data)
            self.price_records = prices_data["prices"]

            users_response = requests.get(url=SHEETY_URL+"/users", headers=SHEETY_HEADERS)
            users_response.raise_for_status()
            users_data = users_response.json()
            print(users_data)
            self.user_records = users_data["users"]
        except HTTPError as err:
            print("There was an error getting data")
            print(err)
        except KeyError as err:
            print("There was an error getting data with a particular key")
            print(err)




    def update_iata(self, index, update):
        try:
            self.price_records[index] = update
            update_url = SHEETY_URL+"/prices" + f"/{update["id"]}"
            print("updating data")
            print(update)

            update_data = {"price": update}

            response = requests.put(url=update_url, headers=SHEETY_HEADERS, json=update_data)
            response.raise_for_status()
        except HTTPError as err:
            print("There was an error getting data")
