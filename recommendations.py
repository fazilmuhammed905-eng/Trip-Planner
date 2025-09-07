import random
import json
from datetime import datetime

class AIRecommendations:
    def __init__(self):
        self.destinations_db = {
            "paris": {
                "attractions": ["Eiffel Tower", "Louvre Museum", "Notre-Dame", "Arc de Triomphe", "Champs-Élysées"],
                "activities": ["Seine River Cruise", "Montmartre Walk", "Wine Tasting", "Art Gallery Tour"],
                "restaurants": ["Le Comptoir", "L'Ami Jean", "Bistrot Paul Bert", "Septime"],
                "budget_ranges": {"budget": 50, "mid": 150, "luxury": 300}
            },
            "tokyo": {
                "attractions": ["Tokyo Tower", "Senso-ji Temple", "Shibuya Crossing", "Imperial Palace"],
                "activities": ["Sushi Making Class", "Cherry Blossom Viewing", "Anime Tour", "Traditional Tea Ceremony"],
                "restaurants": ["Sukiyabashi Jiro", "Ramen Yashichi", "Kozasa", "Narisawa"],
                "budget_ranges": {"budget": 60, "mid": 180, "luxury": 400}
            },
            "rome": {
                "attractions": ["Colosseum", "Vatican City", "Trevi Fountain", "Roman Forum"],
                "activities": ["Pasta Making Class", "Vespa Tour", "Catacombs Visit", "Wine Tasting in Trastevere"],
                "restaurants": ["Da Enzo", "Trattoria Monti", "Il Pagliaccio", "Armando al Pantheon"],
                "budget_ranges": {"budget": 45, "mid": 120, "luxury": 250}
            }
        }
        self.preferences_keywords = {
            "art": ["museum", "gallery", "art tour", "cultural sites"],
            "food": ["cooking class", "food tour", "wine tasting", "local cuisine"],
            "adventure": ["hiking", "water sports", "extreme sports", "outdoor activities"],
            "history": ["historical sites", "monuments", "archaeological sites", "guided tours"],
            "nightlife": ["bars", "clubs", "entertainment", "live music"],
            "nature": ["parks", "gardens", "nature walks", "scenic views"]
        }

    def generate_itinerary(self, destination, days, budget, preferences):
        destination_lower = destination.lower()
        if destination_lower not in self.destinations_db:
            return self._generate_generic_itinerary(destination, days, budget, preferences)
        dest_data = self.destinations_db[destination_lower]
        daily_budget = budget / days
        budget_category = "budget"
        if daily_budget > dest_data["budget_ranges"]["mid"]:
            budget_category = "luxury"
        elif daily_budget > dest_data["budget_ranges"]["budget"]:
            budget_category = "mid"
        itinerary = []
        for day in range(1, days + 1):
            day_plan = {
                "day": day,
                "date": f"Day {day}",
                "activities": [],
                "estimated_cost": 0
            }
            morning_activity = self._get_preference_based_activity(dest_data, preferences, "morning")
            day_plan["activities"].append({
                "time": "9:00 AM",
                "activity": morning_activity,
                "type": "attraction",
                "estimated_cost": self._get_activity_cost(budget_category, "attraction")
            })
            afternoon_activity = self._get_preference_based_activity(dest_data, preferences, "afternoon")
            day_plan["activities"].append({
                "time": "2:00 PM",
                "activity": afternoon_activity,
                "type": "activity",
                "estimated_cost": self._get_activity_cost(budget_category, "activity")
            })
            restaurant = random.choice(dest_data["restaurants"])
            day_plan["activities"].append({
                "time": "7:00 PM",
                "activity": f"Dinner at {restaurant}",
                "type": "dining",
                "estimated_cost": self._get_activity_cost(budget_category, "dining")
            })
            day_plan["estimated_cost"] = sum(activity["estimated_cost"] for activity in day_plan["activities"])
            itinerary.append(day_plan)
        return itinerary

    def _get_preference_based_activity(self, dest_data, preferences, time_of_day):
        if not preferences:
            return random.choice(dest_data["attractions"] + dest_data["activities"])
        preference_activities = []
        for pref in preferences.lower().split():
            if pref in self.preferences_keywords:
                preference_activities.extend(self.preferences_keywords[pref])
        matching_activities = []
        all_activities = dest_data["attractions"] + dest_data["activities"]
        for activity in all_activities:
            for pref_keyword in preference_activities:
                if pref_keyword.lower() in activity.lower():
                    matching_activities.append(activity)
                    break
        if matching_activities:
            return random.choice(matching_activities)
        else:
            return random.choice(all_activities)

    def _get_activity_cost(self, budget_category, activity_type):
        cost_multipliers = {
            "budget": {"attraction": 15, "activity": 25, "dining": 20},
            "mid": {"attraction": 30, "activity": 50, "dining": 45},
            "luxury": {"attraction": 60, "activity": 100, "dining": 80}
        }
        base_cost = cost_multipliers[budget_category][activity_type]
        return base_cost + random.randint(-5, 10)

    def _generate_generic_itinerary(self, destination, days, budget, preferences):
        itinerary = []
        daily_budget = budget / days
        generic_activities = [
            "Explore city center", "Visit local museum", "Try local cuisine",
            "Walking tour", "Shopping district visit", "Local market exploration",
            "Cultural site visit", "Scenic viewpoint", "Traditional restaurant"
        ]
        for day in range(1, days + 1):
            day_plan = {
                "day": day,
                "date": f"Day {day}",
                "activities": [
                    {
                        "time": "9:00 AM",
                        "activity": f"{random.choice(generic_activities)} in {destination}",
                        "type": "attraction",
                        "estimated_cost": daily_budget * 0.3
                    },
                    {
                        "time": "2:00 PM",
                        "activity": f"{random.choice(generic_activities)} in {destination}",
                        "type": "activity",
                        "estimated_cost": daily_budget * 0.4
                    },
                    {
                        "time": "7:00 PM",
                        "activity": f"Dinner at local restaurant in {destination}",
                        "type": "dining",
                        "estimated_cost": daily_budget * 0.3
                    }
                ],
                "estimated_cost": daily_budget
            }
            itinerary.append(day_plan)
        return itinerary
