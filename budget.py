"""
Travel Planner Budget Calculator
This module handles hardcoded calculations for trip costs, expense breakdowns,
and provides optimization tips.
"""

def estimate_flight_cost(destination: str, budget_tier: str) -> float:
    """
    Estimates roundtrip flight cost per person based on destination and budget tier.
    Detects if the destination is domestic (India) or international.
    """
    dest_lower = destination.strip().lower()
    domestic_keywords = ["goa", "manali", "delhi", "mumbai", "bengaluru", "kolkata", "chennai", "jaipur", "udaipur", "kerala", "shimla", "srinagar", "agra"]
    
    is_domestic = any(k in dest_lower for k in domestic_keywords)
    
    if is_domestic:
        costs = {
            "Budget": 5000.0,
            "Moderate": 10000.0,
            "Luxury": 25000.0
        }
    else:
        # International flights (e.g. Paris, Tokyo, Rome)
        costs = {
            "Budget": 40000.0,
            "Moderate": 65000.0,
            "Luxury": 100000.0
        }
    return costs.get(budget_tier, 10000.0)

def estimate_total_cost(duration_days: int, budget_tier: str, destination: str = "", num_travelers: int = 1) -> float:
    """
    Estimates total cost based on stays (duration_days * daily rate scaled by traveler count)
    and flat roundtrip flight costs per person.
    """
    import math
    rates = {
        "Budget": 1500.0,
        "Moderate": 5000.0,
        "Luxury": 15000.0
    }
    daily_rate_per_person = rates.get(budget_tier, 5000.0)
    
    # Stay allocations for scaling logic
    if budget_tier == "Budget":
        alloc = {
            "Accommodation": 0.40,
            "Food": 0.30,
            "Activities": 0.15,
            "Transport": 0.15
        }
    elif budget_tier == "Moderate":
        alloc = {
            "Accommodation": 0.40,
            "Food": 0.30,
            "Activities": 0.15,
            "Transport": 0.15
        }
    else:  # Luxury
        alloc = {
            "Accommodation": 0.45,
            "Food": 0.20,
            "Activities": 0.20,
            "Transport": 0.15
        }
        
    # Scale each component logically:
    # 1. Accommodation: shared double occupancy rooms = ceil(num_travelers / 2)
    rooms = math.ceil(num_travelers / 2)
    accommodation_cost = (daily_rate_per_person * alloc["Accommodation"]) * duration_days * rooms
    
    # 2. Food & Dining: scales linearly per person
    food_cost = (daily_rate_per_person * alloc["Food"]) * duration_days * num_travelers
    
    # 3. Activities: scales linearly per person
    activities_cost = (daily_rate_per_person * alloc["Activities"]) * duration_days * num_travelers
    
    # 4. Local Transport: scales slightly discounted for group transport (sharing cabs/rides)
    transport_factor = 1.0 + 0.5 * (num_travelers - 1)
    transport_cost = (daily_rate_per_person * alloc["Transport"]) * duration_days * transport_factor
    
    stay_cost = accommodation_cost + food_cost + activities_cost + transport_cost
    flight_cost = estimate_flight_cost(destination, budget_tier) * num_travelers
    
    return stay_cost + flight_cost

def get_expense_breakdown(total_cost: float, budget_tier: str, destination: str = "", duration_days: int = 1, num_travelers: int = 1) -> dict:
    """
    Returns a dictionary of category breakdowns based on total cost, budget tier, flight costs, and travelers.
    """
    import math
    rates = {
        "Budget": 1500.0,
        "Moderate": 5000.0,
        "Luxury": 15000.0
    }
    daily_rate_per_person = rates.get(budget_tier, 5000.0)
    
    # Stay allocations
    if budget_tier == "Budget":
        alloc = {
            "Accommodation": 0.40,
            "Food": 0.30,
            "Activities": 0.15,
            "Transport": 0.15
        }
        accommodation_label = "Accommodation (Hostels/Homestays)"
        food_label = "Food & Local Dining"
        activities_label = "Activities & Sightseeing"
        transport_label = "Local Transport"
    elif budget_tier == "Moderate":
        alloc = {
            "Accommodation": 0.40,
            "Food": 0.30,
            "Activities": 0.15,
            "Transport": 0.15
        }
        accommodation_label = "Accommodation (3-Star Hotels/Guesthouses)"
        food_label = "Food & Dining (Cafes & Restaurants)"
        activities_label = "Activities & Guided Tours"
        transport_label = "Local Transport & Intercity"
    else:  # Luxury
        alloc = {
            "Accommodation": 0.45,
            "Food": 0.20,
            "Activities": 0.20,
            "Transport": 0.15
        }
        accommodation_label = "Accommodation (5-Star Resorts/Villas)"
        food_label = "Fine Dining & Food Tours"
        activities_label = "Exclusive Activities & Private Tours"
        transport_label = "Private Chauffeur & Transfers"

    # Scale components
    rooms = math.ceil(num_travelers / 2)
    accommodation_cost = round((daily_rate_per_person * alloc["Accommodation"]) * duration_days * rooms, 2)
    food_cost = round((daily_rate_per_person * alloc["Food"]) * duration_days * num_travelers, 2)
    activities_cost = round((daily_rate_per_person * alloc["Activities"]) * duration_days * num_travelers, 2)
    
    transport_factor = 1.0 + 0.5 * (num_travelers - 1)
    transport_cost = round((daily_rate_per_person * alloc["Transport"]) * duration_days * transport_factor, 2)
    
    flight_cost = round(estimate_flight_cost(destination, budget_tier) * num_travelers, 2)
    
    breakdown = {
        accommodation_label: accommodation_cost,
        food_label: food_cost,
        activities_label: activities_cost,
        transport_label: transport_cost,
        "Roundtrip Flights (Estimated)": flight_cost
    }
    return breakdown

def get_budget_optimization_tips(budget_tier: str) -> list:
    """
    Returns simple, beginner-friendly optimization tips for the selected tier.
    """
    tips = {
        "Budget": [
            "Use public transit (buses, local trains) or rent a scooter rather than taking private cabs.",
            "Eat at local street food stalls and markets, which are cheap, fresh, and authentic.",
            "Look for free entry days at museums, explore nature trails, and check out public beaches."
        ],
        "Moderate": [
            "Book hotels that include free breakfast to save on morning dining expenses.",
            "Compare package activities versus booking them independently to find early-bird discounts.",
            "Consider a mix of local travel (autorickshaws) and occasional rideshares for convenience without high cost."
        ],
        "Luxury": [
            "Inquire about complimentary upgrades or resort credits at luxury hotels.",
            "Hire a private local chauffeur for the duration of the trip for maximum comfort and flexibility.",
            "Book private guided experiences for a tailored, crowd-free sightseeing journey."
        ]
    }
    return tips.get(budget_tier, [])
