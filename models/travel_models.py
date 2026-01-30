from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class TripStatus(str, Enum):
    PLANNING = "planning"
    BOOKED = "booked"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class BookingStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    MODIFIED = "modified"

class ExpenseCategory(str, Enum):
    FLIGHT = "flight"
    HOTEL = "hotel"
    MEALS = "meals"
    TRANSPORT = "transport"
    ACTIVITIES = "activities"
    OTHER = "other"

class UserPreferences(BaseModel):
    seat_preference: Optional[str] = Field(default="aisle", description="Preferred seat type")
    hotel_type: Optional[str] = Field(default="business", description="Preferred hotel category")
    dietary_needs: List[str] = Field(default_factory=list, description="Dietary restrictions")
    loyalty_programs: Dict[str, str] = Field(default_factory=dict, description="Loyalty program numbers")
    language: str = Field(default="en", description="Preferred language")
    budget_limit: Optional[float] = Field(default=None, description="Trip budget limit")

class TravelPolicy(BaseModel):
    max_flight_cost: float = Field(description="Maximum allowed flight cost")
    max_hotel_cost: float = Field(description="Maximum allowed hotel cost per night")
    preferred_vendors: List[str] = Field(default_factory=list, description="Preferred booking vendors")
    approval_required_above: float = Field(description="Amount requiring approval")
    advance_booking_days: int = Field(default=7, description="Minimum advance booking days")

class FlightBooking(BaseModel):
    booking_ref: str = Field(description="Booking reference")
    airline: str = Field(description="Airline name")
    flight_number: str = Field(description="Flight number")
    departure_airport: str = Field(description="Departure airport code")
    arrival_airport: str = Field(description="Arrival airport code")
    departure_time: datetime = Field(description="Departure time")
    arrival_time: datetime = Field(description="Arrival time")
    seat: Optional[str] = Field(default=None, description="Assigned seat")
    cost: float = Field(description="Flight cost")
    status: BookingStatus = Field(default=BookingStatus.PENDING)

class HotelBooking(BaseModel):
    booking_ref: str = Field(description="Booking reference")
    hotel_name: str = Field(description="Hotel name")
    address: str = Field(description="Hotel address")
    check_in: datetime = Field(description="Check-in date")
    check_out: datetime = Field(description="Check-out date")
    room_type: str = Field(description="Room type")
    cost_per_night: float = Field(description="Cost per night")
    total_cost: float = Field(description="Total cost")
    status: BookingStatus = Field(default=BookingStatus.PENDING)

class Expense(BaseModel):
    id: str = Field(description="Expense ID")
    category: ExpenseCategory = Field(description="Expense category")
    amount: float = Field(description="Expense amount")
    currency: str = Field(default="USD", description="Currency")
    description: str = Field(description="Expense description")
    date: datetime = Field(description="Expense date")
    receipt_url: Optional[str] = Field(default=None, description="Receipt image URL")
    policy_compliant: bool = Field(default=True, description="Policy compliance status")

class Trip(BaseModel):
    trip_id: str = Field(description="Unique trip identifier")
    user_id: str = Field(description="User identifier")
    destination: str = Field(description="Trip destination")
    start_date: datetime = Field(description="Trip start date")
    end_date: datetime = Field(description="Trip end date")
    status: TripStatus = Field(default=TripStatus.PLANNING)
    flights: List[FlightBooking] = Field(default_factory=list)
    hotels: List[HotelBooking] = Field(default_factory=list)
    expenses: List[Expense] = Field(default_factory=list)
    total_budget: float = Field(description="Total trip budget")
    spent_amount: float = Field(default=0.0, description="Amount spent so far")

class BookingRequest(BaseModel):
    trip_id: str = Field(description="Trip ID")
    booking_type: str = Field(description="Type of booking (flight, hotel, etc.)")
    preferences: Dict[str, Any] = Field(description="Booking preferences")
    budget_limit: Optional[float] = Field(default=None, description="Budget limit for this booking")

class BookingResponse(BaseModel):
    success: bool = Field(description="Booking success status")
    booking_ref: Optional[str] = Field(default=None, description="Booking reference if successful")
    alternatives: List[Dict[str, Any]] = Field(default_factory=list, description="Alternative options")
    error_message: Optional[str] = Field(default=None, description="Error message if failed")
    policy_violations: List[str] = Field(default_factory=list, description="Policy violations detected")