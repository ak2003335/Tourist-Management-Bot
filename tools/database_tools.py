from typing import Dict, List, Any, Optional
import json
import uuid
from datetime import datetime
# Remove problematic import - models will be imported directly
# from ..models.travel_models import UserPreferences, TravelPolicy, Trip, Expense

# Simulated database storage
_user_preferences_db = {}
_travel_policies_db = {}
_trips_db = {}
_expenses_db = {}

def get_user_preferences(user_id: str) -> Dict[str, Any]:
    """Retrieve user preferences from database"""
    if user_id not in _user_preferences_db:
        # Default preferences for new users
        _user_preferences_db[user_id] = {
            "seat_preference": "aisle",
            "hotel_type": "business",
            "dietary_needs": [],
            "loyalty_programs": {},
            "language": "en",
            "budget_limit": 5000.0
        }
    
    return _user_preferences_db[user_id]

def update_user_preferences(user_id: str, preferences: Dict[str, Any]) -> Dict[str, Any]:
    """Update user preferences in database"""
    if user_id not in _user_preferences_db:
        _user_preferences_db[user_id] = {}
    
    _user_preferences_db[user_id].update(preferences)
    
    return {
        "success": True,
        "user_id": user_id,
        "updated_preferences": _user_preferences_db[user_id],
        "update_time": datetime.now().isoformat()
    }

def get_travel_policy(company_id: str) -> Dict[str, Any]:
    """Retrieve corporate travel policy"""
    if company_id not in _travel_policies_db:
        # Default policy for new companies
        _travel_policies_db[company_id] = {
            "max_flight_cost": 1500.0,
            "max_hotel_cost": 300.0,
            "preferred_vendors": ["Delta", "Marriott", "Hertz"],
            "approval_required_above": 2000.0,
            "advance_booking_days": 7
        }
    
    return _travel_policies_db[company_id]

def validate_policy_compliance(
    company_id: str,
    booking_details: Dict[str, Any]
) -> Dict[str, Any]:
    """Validate booking against corporate policy"""
    policy = get_travel_policy(company_id)
    violations = []
    
    # Check flight cost
    if booking_details.get("flight_cost", 0) > policy["max_flight_cost"]:
        violations.append(f"Flight cost exceeds limit: ${booking_details['flight_cost']} > ${policy['max_flight_cost']}")
    
    # Check hotel cost
    if booking_details.get("hotel_cost_per_night", 0) > policy["max_hotel_cost"]:
        violations.append(f"Hotel cost exceeds limit: ${booking_details['hotel_cost_per_night']} > ${policy['max_hotel_cost']}")
    
    # Check total cost for approval requirement
    total_cost = booking_details.get("total_cost", 0)
    requires_approval = total_cost > policy["approval_required_above"]
    
    return {
        "compliant": len(violations) == 0,
        "violations": violations,
        "requires_approval": requires_approval,
        "policy_details": policy
    }

def save_trip_state(trip: Dict[str, Any]) -> Dict[str, Any]:
    """Persist trip state to database"""
    trip_id = trip.get("trip_id") or str(uuid.uuid4())
    trip["trip_id"] = trip_id
    trip["last_updated"] = datetime.now().isoformat()
    
    _trips_db[trip_id] = trip
    
    return {
        "success": True,
        "trip_id": trip_id,
        "saved_at": trip["last_updated"]
    }

def get_trip_state(trip_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve trip state from database"""
    return _trips_db.get(trip_id)

def get_user_trips(user_id: str) -> List[Dict[str, Any]]:
    """Get all trips for a user"""
    user_trips = []
    for trip in _trips_db.values():
        if trip.get("user_id") == user_id:
            user_trips.append(trip)
    
    return sorted(user_trips, key=lambda x: x.get("start_date", ""), reverse=True)

def save_expense(expense: Dict[str, Any]) -> Dict[str, Any]:
    """Save expense record to database"""
    expense_id = expense.get("id") or str(uuid.uuid4())
    expense["id"] = expense_id
    expense["created_at"] = datetime.now().isoformat()
    
    _expenses_db[expense_id] = expense
    
    return {
        "success": True,
        "expense_id": expense_id,
        "saved_at": expense["created_at"]
    }

def get_trip_expenses(trip_id: str) -> List[Dict[str, Any]]:
    """Get all expenses for a trip"""
    trip_expenses = []
    for expense in _expenses_db.values():
        if expense.get("trip_id") == trip_id:
            trip_expenses.append(expense)
    
    return sorted(trip_expenses, key=lambda x: x.get("date", ""), reverse=True)

def get_expense_summary(trip_id: str) -> Dict[str, Any]:
    """Generate expense summary for a trip"""
    expenses = get_trip_expenses(trip_id)
    
    total_amount = sum(exp.get("amount", 0) for exp in expenses)
    by_category = {}
    
    for expense in expenses:
        category = expense.get("category", "other")
        by_category[category] = by_category.get(category, 0) + expense.get("amount", 0)
    
    policy_violations = [exp for exp in expenses if not exp.get("policy_compliant", True)]
    
    return {
        "trip_id": trip_id,
        "total_expenses": total_amount,
        "expense_count": len(expenses),
        "by_category": by_category,
        "policy_violations": len(policy_violations),
        "violation_details": policy_violations
    }