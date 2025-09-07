import json
import os
from datetime import datetime, timedelta

class ItineraryManager:
    def __init__(self):
        self.trips_file = "data/trips.json"
        self.ensure_data_file()

    def ensure_data_file(self):
        if not os.path.exists(self.trips_file):
            with open(self.trips_file, 'w') as f:
                json.dump({}, f)

    def create_trip(self, username, trip_data):
        try:
            with open(self.trips_file, 'r') as f:
                trips = json.load(f)
            if username not in trips:
                trips[username] = []
            trip_id = f"trip_{len(trips[username]) + 1}_{int(datetime.now().timestamp())}"
            new_trip = {
                "id": trip_id,
                "destination": trip_data["destination"],
                "start_date": trip_data["start_date"],
                "end_date": trip_data["end_date"],
                "budget": trip_data["budget"],
                "preferences": trip_data["preferences"],
                "created_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "itinerary": [],
                "bookings": {},
                "expenses": []
            }
            trips[username].append(new_trip)
            with open(self.trips_file, 'w') as f:
                json.dump(trips, f, indent=4)
            return True, trip_id
        except Exception as e:
            return False, str(e)

    def get_user_trips(self, username):
        try:
            with open(self.trips_file, 'r') as f:
                trips = json.load(f)
            return trips.get(username, [])
        except:
            return []

    def add_activity(self, username, trip_id, activity):
        try:
            with open(self.trips_file, 'r') as f:
                trips = json.load(f)
            for trip in trips.get(username, []):
                if trip["id"] == trip_id:
                    activity["id"] = f"activity_{len(trip['itinerary']) + 1}"
                    trip["itinerary"].append(activity)
                    break
            with open(self.trips_file, 'w') as f:
                json.dump(trips, f, indent=4)
            return True
        except Exception as e:
            return False

    def get_trip_details(self, username, trip_id):
        try:
            with open(self.trips_file, 'r') as f:
                trips = json.load(f)
            for trip in trips.get(username, []):
                if trip["id"] == trip_id:
                    return trip
            return None
        except:
            return None
