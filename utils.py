import json
import os
from datetime import datetime, timedelta

class TravelUtils:
    def __init__(self):
        self.notifications_file = "data/notifications.json"
        self.documents_folder = "data/documents"
        self.ensure_folders()

    def ensure_folders(self):
        folders = ["data", "data/documents"]
        for folder in folders:
            if not os.path.exists(folder):
                os.makedirs(folder)
        if not os.path.exists(self.notifications_file):
            with open(self.notifications_file, 'w') as f:
                json.dump({}, f)

    def add_notification(self, username, message, trip_id=None):
        try:
            with open(self.notifications_file, 'r') as f:
                notifications = json.load(f)
            if username not in notifications:
                notifications[username] = []
            notification = {
                "id": len(notifications[username]) + 1,
                "message": message,
                "trip_id": trip_id,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "read": False
            }
            notifications[username].append(notification)
            with open(self.notifications_file, 'w') as f:
                json.dump(notifications, f, indent=4)
            return True
        except Exception as e:
            return False

    def get_notifications(self, username):
        try:
            with open(self.notifications_file, 'r') as f:
                notifications = json.load(f)
            return notifications.get(username, [])
        except:
            return []

    def mark_notification_read(self, username, notification_id):
        try:
            with open(self.notifications_file, 'r') as f:
                notifications = json.load(f)
            for notif in notifications.get(username, []):
                if notif["id"] == notification_id:
                    notif["read"] = True
                    break
            with open(self.notifications_file, 'w') as f:
                json.dump(notifications, f, indent=4)
            return True
        except:
            return False

    def save_document(self, username, trip_id, document_name, document_content):
        try:
            user_doc_folder = os.path.join(self.documents_folder, username)
            if not os.path.exists(user_doc_folder):
                os.makedirs(user_doc_folder)
            trip_doc_folder = os.path.join(user_doc_folder, trip_id)
            if not os.path.exists(trip_doc_folder):
                os.makedirs(trip_doc_folder)
            doc_path = os.path.join(trip_doc_folder, document_name)
            with open(doc_path, 'w') as f:
                f.write(document_content)
            return True, doc_path
        except Exception as e:
            return False, str(e)

    def get_user_documents(self, username, trip_id=None):
        try:
            user_doc_folder = os.path.join(self.documents_folder, username)
            if not os.path.exists(user_doc_folder):
                return []
            if trip_id:
                trip_doc_folder = os.path.join(user_doc_folder, trip_id)
                if not os.path.exists(trip_doc_folder):
                    return []
                return os.listdir(trip_doc_folder)
            else:
                all_docs = []
                for trip_folder in os.listdir(user_doc_folder):
                    trip_path = os.path.join(user_doc_folder, trip_folder)
                    if os.path.isdir(trip_path):
                        docs = os.listdir(trip_path)
                        for doc in docs:
                            all_docs.append(f"{trip_folder}/{doc}")
                return all_docs
        except:
            return []

    def validate_date(self, date_string):
        try:
            datetime.strptime(date_string, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def calculate_trip_duration(self, start_date, end_date):
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")
            duration = (end - start).days + 1
            return duration
        except:
            return 0

    def generate_packing_list(self, destination, duration, season="summer"):
        essentials = [
            "Passport/ID", "Tickets", "Phone charger", "Medications",
            "Underwear", "Socks", "Toothbrush", "Toothpaste"
        ]
        clothing_summer = ["T-shirts", "Shorts", "Dress/Casual wear", "Sandals", "Sunglasses", "Hat", "Swimwear", "Light jacket"]
        clothing_winter = ["Warm jacket", "Sweaters", "Long pants", "Boots", "Gloves", "Scarf", "Thermal underwear", "Warm socks"]
        packing_list = essentials.copy()
        if season.lower() == "winter":
            packing_list.extend(clothing_winter)
        else:
            packing_list.extend(clothing_summer)
        if duration > 7:
            packing_list.extend(["Laundry detergent", "Extra shoes", "Formal wear"])
        return packing_list
