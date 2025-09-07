import json
from datetime import datetime

class BudgetTracker:
    def __init__(self):
        pass

    def add_expense(self, username, trip_id, expense_data):
        try:
            with open("data/trips.json", 'r') as f:
                trips = json.load(f)
            for trip in trips.get(username, []):
                if trip["id"] == trip_id:
                    expense = {
                        "id": f"expense_{len(trip['expenses']) + 1}",
                        "category": expense_data["category"],
                        "amount": float(expense_data["amount"]),
                        "description": expense_data["description"],
                        "date": expense_data.get("date", datetime.now().strftime("%Y-%m-%d"))
                    }
                    trip["expenses"].append(expense)
                    break
            with open("data/trips.json", 'w') as f:
                json.dump(trips, f, indent=4)
            return True
        except Exception as e:
            return False

    def get_trip_expenses(self, username, trip_id):
        try:
            with open("data/trips.json", 'r') as f:
                trips = json.load(f)
            for trip in trips.get(username, []):
                if trip["id"] == trip_id:
                    return trip["expenses"]
            return []
        except:
            return []

    def calculate_total_spent(self, username, trip_id):
        expenses = self.get_trip_expenses(username, trip_id)
        return sum(expense["amount"] for expense in expenses)

    def get_budget_status(self, username, trip_id):
        try:
            with open("data/trips.json", 'r') as f:
                trips = json.load(f)
            for trip in trips.get(username, []):
                if trip["id"] == trip_id:
                    budget = float(trip["budget"])
                    spent = self.calculate_total_spent(username, trip_id)
                    remaining = budget - spent
                    percentage = (spent / budget) * 100 if budget > 0 else 0
                    return {
                        "budget": budget,
                        "spent": spent,
                        "remaining": remaining,
                        "percentage": percentage,
                        "status": "Over Budget" if remaining < 0 else "Within Budget"
                    }
            return None
        except:
            return None

    def get_expense_categories(self, username, trip_id):
        expenses = self.get_trip_expenses(username, trip_id)
        categories = {}
        for expense in expenses:
            category = expense["category"]
            if category not in categories:
                categories[category] = 0
            categories[category] += expense["amount"]
        return categories
