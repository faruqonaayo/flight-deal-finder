import os
import time
import smtplib

from data_manager import DataManager
from flight_data import find_cheapest_flight
from flight_search import FlightSearch
import datetime as dt
from notification_manager import NotificationManager

ORIGIN_CITY_CODE = "YWG"

flight_search = FlightSearch()
notification_manager = NotificationManager()
data_manager = DataManager()

sheet_prices_data = data_manager.price_records
print(data_manager.user_records)

for record in sheet_prices_data:
    index = sheet_prices_data.index(record)
    if record['iataCode'] == "":
        record['iataCode'] = flight_search.get_iata_code(record["city"])
        data_manager.update_iata(index,record)


today =dt.datetime.today() + dt.timedelta(days=1)
next_six_months = today + dt.timedelta(days=180)

for record in sheet_prices_data:
    if record['iataCode'] == "":
        continue
    flight_offers =  flight_search.find_flights(origin_city_code=ORIGIN_CITY_CODE,
                                     destination_city_code=record["iataCode"],
                                     departure_date=today,
                                     return_date=next_six_months)

    cheapest_flight = find_cheapest_flight(flight_offers)
    time.sleep(2)

    if cheapest_flight is None:
        # checking for non direct flight
        flight_offers = flight_search.find_flights(origin_city_code=ORIGIN_CITY_CODE,
                                     destination_city_code=record["iataCode"],
                                     departure_date=today,
                                     return_date=next_six_months, is_direct=False)
        cheapest_flight = find_cheapest_flight(flight_offers)

    if cheapest_flight is not None and float(cheapest_flight.price) < float(record["lowestPrice"]):
        index = sheet_prices_data.index(record)
        record['lowestPrice'] = cheapest_flight.price
        data_manager.update_iata(index, record)
        print(f"Updated {record["iataCode"]} data with a new price")
        # sending text to user
        # notification_manager.send_notification(f"Lowest Price Alert!🚨:\n"
        #                                        f"- For only {record['lowestPrice']} "
        #                                        f"you can fly from {cheapest_flight.origin_city_code} to "
        #                                        f"{cheapest_flight.destination_city_code}, on "
        #                                        f"{cheapest_flight.departure_date} until {cheapest_flight.return_date}")

        # sending email to users
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            my_email = os.getenv("app_email")
            connection.login(user=my_email,password=os.getenv("email_pw"))

            users_data = data_manager.user_records
            for user in users_data:
                print(user)
                print(user["whatIsYourEmail"])
                print(my_email)
                connection.sendmail(from_addr=my_email,
                                    to_addrs= user["whatIsYourEmail"],
                                    msg="Subject:Lowest Price Alert!\n\n"
                                        f"- For only {record['lowestPrice']} "
                                        f"you can fly from {cheapest_flight.origin_city_code} to "
                                        f"{cheapest_flight.destination_city_code}, on "
                                        f"{cheapest_flight.departure_date} until {cheapest_flight.return_date}"
                                    )
