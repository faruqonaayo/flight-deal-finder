from data_manager import DataManager
from flight_data import find_cheapest_flight
from flight_search import FlightSearch
import datetime as dt
from notification_manager import NotificationManager

ORIGIN_CITY_CODE = "YWG"

flight_search = FlightSearch()
notification_manager = NotificationManager()
data_manager = DataManager()

sheet_data = data_manager.records

for record in sheet_data:
    index = sheet_data.index(record)
    if record['iataCode'] == "":
        record['iataCode'] = flight_search.get_iata_code(record["city"])
        data_manager.update_iata(index,record)


today =dt.datetime.today()
next_six_months = today + dt.timedelta(days=180)

for record in sheet_data:
    if record['iataCode'] == "":
        continue
    flight_offers =  flight_search.find_flights(origin_city_code=ORIGIN_CITY_CODE,
                                     destination_city_code=record["iataCode"],
                                     departure_date=today,
                                     return_date=next_six_months)

    cheapest_flight = find_cheapest_flight(flight_offers)
    print(cheapest_flight)

    if cheapest_flight is not None and float(cheapest_flight.price) < float(record["lowestPrice"]):
        index = sheet_data.index(record)
        record['lowestPrice'] = cheapest_flight.price
        data_manager.update_iata(index, record)
        notification_manager.send_notification(f"Lowest Price Alert!🚨:\n"
                                               f"- For only {record['lowestPrice']} "
                                               f"you can fly from {cheapest_flight.origin_city_code} to "
                                               f"{cheapest_flight.destination_city_code}, on "
                                               f"{cheapest_flight.departure_date} until {cheapest_flight.return_date}")


