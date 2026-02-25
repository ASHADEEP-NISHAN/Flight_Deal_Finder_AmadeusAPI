#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

from data_manager import DataManager
from flight_search import FlightSearch
import time
import asyncio

async def fill_iata_codes():
    data_manager = DataManager()
    sheet_data = data_manager.get_destination_data()

    if sheet_data[0]["iataCode"] == "":
        flight_search = FlightSearch()

        tasks = []
        for row in sheet_data:
            tasks.append(update_row(row, flight_search))

        await asyncio.gather(*tasks)

        print(f"sheet_data:\n {sheet_data}")

        data_manager.destination_data = sheet_data
        data_manager.update_destination_codes()


async def update_row(row, flight_search):
    row["iataCode"] =  flight_search.get_destination_code(row["city"])
    time.sleep(2)


if __name__ == "__main__":
    asyncio.run(fill_iata_codes())