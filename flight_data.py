class FlightData:
    def __init__(self, origin_city_code, destination_city_code, departure_date, return_date, price, stops):
        self.origin_city_code = origin_city_code
        self.destination_city_code = destination_city_code
        self.departure_date = departure_date
        self.return_date = return_date
        self.price = price
        self.stops = stops


def find_cheapest_flight(data):
    """
    This function searches for cheapest flight based on price from a list of flight data and returns the cheapest flight
    :param data: this is the list of flight data fetched from the API
    :return: FlightData object
    """
    if not data:
        return None

    first_flight = data[0]
    nr_stops = len(first_flight["itineraries"][0]["segments"]) - 1
    cheapest_price = first_flight["price"]["total"]
    origin = first_flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
    destination = first_flight["itineraries"][0]["segments"][nr_stops]["arrival"]["iataCode"]
    departure_date = first_flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
    return_date = first_flight["itineraries"][1]["segments"][0]["departure"]["at"].split("T")[0]

    for flight in data:
        flight_price = flight["price"]["total"]
        if flight_price < cheapest_price:
            cheapest_price = flight.price
            origin = flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
            destination = flight["itineraries"][0]["segments"][nr_stops]["arrival"]["iataCode"]
            departure_date = flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
            return_date = flight["itineraries"][1]["segments"][0]["arrival"]["at"].split("T")[0]

    return FlightData(origin_city_code=origin,
                      destination_city_code=destination,
                      departure_date=departure_date,
                      return_date=return_date,
                      price=cheapest_price,
                      stops=nr_stops)
