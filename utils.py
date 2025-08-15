import json
import os
from datetime import datetime, timedelta
import random

def load_destinations():
    """Load destination data from JSON file"""
    # Create destinations directory if it doesn't exist
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    # Create sample data if file doesn't exist
    destinations_file = os.path.join(data_dir, 'destinations.json')
    
    # Define the new destination
    new_destination = {
        "id": 11,
        "name": "Maldives",
        "country": "Maldives",
        "description": "A tropical paradise with crystal clear waters, white sandy beaches, and luxurious overwater bungalows.",
        "image": "static/images/maldives.jpg",
        "cost_index": 1.0,
        "popular_activities": ["Snorkeling", "Scuba Diving", "Island Hopping", "Sunset Cruises", "Spa Treatments"],
        "gallery_images": [
            "static/images/maldives/snorkeling.jpg",
            "static/images/maldives/scuba_diving.jpg",
            "static/images/maldives/island_hopping.jpg",
            "static/images/maldives/sunset_cruise.jpg",
            "static/images/maldives/spa_treatments.jpg"
        ]
    }
    
    if not os.path.exists(destinations_file):
        # Create initial sample data
        sample_destinations = [
            {
                "id": 1,
                "name": "Paris",
                "country": "France",
                "description": "The City of Light famous for the Eiffel Tower and world-class cuisine.",
                "image": "static/images/paris.jpg",
                "cost_index": 0.8,
                "popular_activities": ["Eiffel Tower", "Louvre Museum", "Notre Dame", "Seine River Cruise"],
                "gallery_images": [
                    "static/images/paris/eiffel_tower.jpg",
                    "static/images/paris/louvre_museum.jpg",
                    "static/images/paris/notre_dame.jpg",
                    "static/images/paris/seine_cruise.jpg"
                ]
            },
            {
                "id": 2,
                "name": "Tokyo",
                "country": "Japan",
                "description": "A bustling metropolis blending ultramodern and traditional.",
                "image": "static/images/tokyo.jpg",
                "cost_index": 0.9,
                "popular_activities": ["Tokyo Tower", "Senso-ji Temple", "Shibuya Crossing", "Tsukiji Fish Market"],
                "gallery_images": [
                    "static/images/tokyo/tokyo_tower.jpg",
                    "static/images/tokyo/senso_ji_temple.jpg",
                    "static/images/tokyo/shibuya_crossing.jpg",
                    "static/images/tokyo/tsukiji_market.jpg"
                ]
            },
            {
                "id": 3,
                "name": "New York City",
                "country": "USA",
                "description": "The Big Apple with iconic skyscrapers and diverse neighborhoods.",
                "image": "static/images/newyork.jpg",
                "cost_index": 1.0,
                "popular_activities": ["Times Square", "Central Park", "Statue of Liberty", "Broadway Show"],
                "gallery_images": [
                    "static/images/newyork/times_square.jpg",
                    "static/images/newyork/central_park.jpg",
                    "static/images/newyork/statue_liberty.jpg",
                    "static/images/newyork/broadway.jpg"
                ]
            },
            {
                "id": 4,
                "name": "Rome",
                "country": "Italy",
                "description": "The Eternal City with ancient ruins and Renaissance masterpieces.",
                "image": "static/images/rome.jpg",
                "cost_index": 0.7,
                "popular_activities": ["Colosseum", "Vatican Museums", "Roman Forum", "Trevi Fountain"],
                "gallery_images": [
                    "static/images/rome/colosseum.jpg",
                    "static/images/rome/vatican_museums.jpg",
                    "static/images/rome/roman_forum.jpg",
                    "static/images/rome/trevi_fountain.jpg"
                ]
            },
            {
                "id": 5,
                "name": "Bali",
                "country": "Indonesia",
                "description": "A tropical paradise known for beaches, temples, and rice terraces.",
                "image": "static/images/bali.jpg",
                "cost_index": 0.5,
                "popular_activities": ["Ubud Monkey Forest", "Tanah Lot Temple", "Tegallalang Rice Terraces", "Kuta Beach"],
                "gallery_images": [
                    "static/images/bali/ubud_monkey_forest.jpg",
                    "static/images/bali/tanah_lot_temple.jpg",
                    "static/images/bali/tegallalang_rice_terraces.jpg",
                    "static/images/bali/kuta_beach.jpg"
                ]
            },
            # Additional destinations
            {
                "id": 6,
                "name": "Barcelona",
                "country": "Spain",
                "description": "A vibrant city known for stunning architecture and Mediterranean beaches.",
                "image": "static/images/barcelona.jpg",
                "cost_index": 0.7,
                "popular_activities": ["Sagrada Familia", "Park Güell", "La Rambla", "Gothic Quarter"],
                "gallery_images": [
                    "static/images/barcelona/sagrada_familia.jpg",
                    "static/images/barcelona/park_guell.jpg",
                    "static/images/barcelona/la_rambla.jpg",
                    "static/images/barcelona/gothic_quarter.jpg"
                ]
            },
            {
                "id": 7,
                "name": "Sydney",
                "country": "Australia",
                "description": "A stunning harbor city with iconic landmarks and beautiful beaches.",
                "image": "static/images/sydney.jpg",
                "cost_index": 0.9,
                "popular_activities": ["Sydney Opera House", "Harbour Bridge", "Bondi Beach", "Royal Botanic Garden"],
                "gallery_images": [
                    "static/images/sydney/opera_house.jpg",
                    "static/images/sydney/harbour_bridge.jpg",
                    "static/images/sydney/bondi_beach.jpg",
                    "static/images/sydney/botanic_garden.jpg"
                ]
            },
            {
                "id": 8,
                "name": "Santorini",
                "country": "Greece",
                "description": "A breathtaking island with white-washed buildings and blue domes.",
                "image": "static/images/santorini.jpg",
                "cost_index": 0.8,
                "popular_activities": ["Oia Sunset", "Fira Town", "Black Sand Beach", "Caldera Cruise"],
                "gallery_images": [
                    "static/images/santorini/oia_sunset.jpg",
                    "static/images/santorini/fira_town.jpg",
                    "static/images/santorini/black_sand_beach.jpg",
                    "static/images/santorini/caldera_cruise.jpg"
                ]
            },
            {
                "id": 9,
                "name": "Kyoto",
                "country": "Japan",
                "description": "Japan's cultural capital with thousands of classical Buddhist temples.",
                "image": "static/images/kyoto.jpg",
                "cost_index": 0.8,
                "popular_activities": ["Fushimi Inari Shrine", "Kinkaku-ji Temple", "Arashiyama Bamboo Grove", "Gion District"],
                "gallery_images": [
                    "static/images/kyoto/fushimi_inari.jpg",
                    "static/images/kyoto/kinkaku_ji.jpg",
                    "static/images/kyoto/bamboo_grove.jpg",
                    "static/images/kyoto/gion_district.jpg"
                ]
            },
            {
                "id": 10,
                "name": "Marrakech",
                "country": "Morocco",
                "description": "A magical place with markets, gardens, palaces, and mosques.",
                "image": "static/images/marrakech.jpg",
                "cost_index": 0.5,
                "popular_activities": ["Jemaa el-Fnaa", "Bahia Palace", "Majorelle Garden", "Medina Souks"],
                "gallery_images": [
                    "static/images/marrakech/jemaa_el_fnaa.jpg",
                    "static/images/marrakech/bahia_palace.jpg",
                    "static/images/marrakech/majorelle_garden.jpg",
                    "static/images/marrakech/medina_souks.jpg"
                ]
            },
            new_destination  # Add the new destination
        ]
        with open(destinations_file, 'w') as f:
            json.dump(sample_destinations, f)
    else:
        # File exists, check if we need to add the new destination
        with open(destinations_file, 'r') as f:
            destinations = json.load(f)
        
        # Check if the new destination already exists
        if not any(d.get('id') == new_destination['id'] for d in destinations):
            destinations.append(new_destination)
            with open(destinations_file, 'w') as f:
                json.dump(destinations, f)
    
    # Load destinations
    with open(destinations_file, 'r') as f:
        return json.load(f)

def generate_itinerary(destination, duration, interests):
    """Generate a daily itinerary based on destination and interests"""
    itinerary = []
    
    # Sample activities based on destination and interests
    all_activities = destination.get("popular_activities", [])
    
    # Add generic activities based on interests
    interest_activities = {
        "Sightseeing": ["Visit local landmarks", "Take a guided tour", "Explore the city center"],
        "Food & Dining": ["Try local cuisine", "Visit a food market", "Enjoy dinner at a popular restaurant"],
        "Nature": ["Visit a local park", "Take a nature hike", "Enjoy the scenic views"],
        "History": ["Visit a museum", "Explore historical sites", "Take a history walking tour"],
        "Adventure": ["Try a local adventure activity", "Go on an excursion", "Explore off the beaten path"],
        "Relaxation": ["Relax at a local spa", "Enjoy a leisurely day", "Find a quiet spot to unwind"]
    }
    
    for interest in interests:
        if interest in interest_activities:
            all_activities.extend(interest_activities[interest])
    
    # Generate daily activities
    start_date = datetime.now() + timedelta(days=30)
    for day in range(1, duration + 1):
        current_date = start_date + timedelta(days=day-1)
        
        # Select 3-4 activities for the day
        num_activities = min(random.randint(3, 4), len(all_activities))
        day_activities = random.sample(all_activities, num_activities) if num_activities > 0 else []
        
        itinerary.append({
            "day": day,
            "date": current_date.strftime("%B %d, %Y"),
            "activities": day_activities
        })
    
    return itinerary

def calculate_budget(destination, duration, travelers, budget_preference):
    """Calculate estimated budget based on trip parameters"""
    # Base costs per person per day in USD
    base_costs = {
        "budget": {
            "accommodation": 50,
            "food": 30,
            "activities": 20,
            "transportation": 10
        },
        "standard": {
            "accommodation": 120,
            "food": 60,
            "activities": 40,
            "transportation": 20
        },
        "luxury": {
            "accommodation": 300,
            "food": 120,
            "activities": 100,
            "transportation": 50
        }
    }
    
    # Apply destination cost index
    cost_index = destination.get("cost_index", 1.0)
    
    # USD to INR conversion rate (approximate)
    usd_to_inr = 83.5
    
    # Calculate costs
    costs = base_costs[budget_preference.lower()]
    budget = {
        "accommodation": round(costs["accommodation"] * duration * travelers * cost_index * usd_to_inr),
        "food": round(costs["food"] * duration * travelers * cost_index * usd_to_inr),
        "activities": round(costs["activities"] * duration * travelers * cost_index * usd_to_inr),
        "transportation": round(costs["transportation"] * duration * travelers * cost_index * usd_to_inr)
    }
    
    # Calculate total
    budget["total"] = sum(budget.values())
    
    # Add currency indicator
    budget["currency"] = "INR"
    
    return budget





