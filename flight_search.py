import os
from urllib.error import HTTPError

import requests

AMADEUS_URL = "https://test.api.amadeus.com"
AMADEUS_TOKEN_URL = "https://test.api.amadeus.com/v1/security/oauth2/token"

class FlightSearch:
    def __init__(self):
        self._get_token()

    def _get_token(self):
        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
        }

        body = {
            "grant_type": "client_credentials",
            "client_id": os.getenv("AMADEUS_API_KEY"),
            "client_secret": os.getenv("AMADEUS_API_SECRET"),
        }

        response = requests.post(AMADEUS_TOKEN_URL, headers=headers, data=body)
        response.raise_for_status()
        data = response.json()
        self.token = data["access_token"]

    def get_iata_code(self, city):
        iata_url = AMADEUS_URL + "/v1/reference-data/locations/cities"
        headers = {
            "Authorization": f"Bearer {self.token}"
        }

        parameters = {
            "keyword": city,
        }
        try:
            response = requests.get(url=iata_url, headers=headers, params=parameters)
            response.raise_for_status()
            data = response.json()
            return data["data"][0]["iataCode"]
        except HTTPError as err:
            print(err)
            return ""
        except KeyError as err:
            print(err)
            return ""

    def find_flights(self, origin_city_code, destination_city_code, departure_date, return_date, is_direct = True):
        cheap_flight_url = AMADEUS_URL + "/v2/shopping/flight-offers"

        headers = {
            "Authorization": f"Bearer {self.token}"
        }

        parameters = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": departure_date.strftime("%Y-%m-%d"),
            "returnDate": return_date.strftime("%Y-%m-%d"),
            "adults": 1,
            "nonStop": str(is_direct).lower(),
            "currencyCode": "CAD",
            "max": "10",
        }
        try:
            response = requests.get(cheap_flight_url, headers=headers, params=parameters)
            response.raise_for_status()

            data = response.json()
            flights_data = data["data"]
            return flights_data
        except HTTPError as err:
            print(err)
            return []
