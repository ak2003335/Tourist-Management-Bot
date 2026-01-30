#!/usr/bin/env python3
"""Booking Agent - Specialized agent for flight and hotel booking operations."""

import asyncio
from typing import Dict, Any, List
from datetime import datetime
import vertexai
from vertexai.generative_models import GenerativeModel
import os
from dotenv import load_dotenv

# Import tools
from tools.inventory_tools import (
    query_flight_availability,
    query_hotel_availability,
    create_flight_booking,
    create_hotel_booking,
    modify_booking,
    cancel_booking
)
from tools.database_tools import (
    get_user_preferences,
    validate_policy_compliance
)

load_dotenv()

class BookingAgent:
    """Specialized agent for flight and hotel booking operations."""
    
    def __init__(self):
        # Initialize Vertex AI
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "lunar-nuance-485719-s5")
        vertexai.init(project=project_id)
        self.model = GenerativeModel("gemini-1.5-flash")
        
        self.system_instruction = """
        You are a specialized Booking Agent focused on flight and hotel reservations.

        RESPONSIBILITIES:
        - Search and compare flight options based on user preferences
        - Find suitable hotel accommodations within budget and policy limits
        - Create, modify, and cancel bookings efficiently
        - Ensure all bookings comply with corporate travel policies
        - Provide alternative options when primary choices are unavailable

        BOOKING PROCESS:
        1. Retrieve user preferences and corporate policies
        2. Search available options using inventory tools
        3. Validate policy compliance before booking
        4. Present 3 best options with clear trade-offs (cost, time, comfort)
        5. Execute booking with confirmation details
        6. Handle modifications and cancellations as needed

        QUALITY STANDARDS:
        - Always check policy compliance before confirming bookings
        - Provide clear cost breakdowns and policy implications
        - Offer alternatives that balance cost, convenience, and policy compliance
        - Maintain booking references and confirmation details
        """
    
    async def process_booking_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Process a booking request with AI assistance."""
        try:
            # Get user preferences
            user_prefs = get_user_preferences(request.get("user_id", "default"))
            
            # Search for options
            if request.get("type") == "flight":
                options = query_flight_availability(
                    request["departure_airport"],
                    request["arrival_airport"],
                    request["departure_date"]
                )
            elif request.get("type") == "hotel":
                options = query_hotel_availability(
                    request["destination"],
                    request["check_in_date"],
                    request["check_out_date"]
                )
            else:
                return {"error": "Invalid booking type"}
            
            # Validate policy compliance
            compliance = validate_policy_compliance(
                request.get("company_id", "default"),
                {"total_cost": request.get("budget", 0)}
            )
            
            return {
                "success": True,
                "options": options,
                "user_preferences": user_prefs,
                "policy_compliance": compliance
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    async def create_booking(self, booking_details: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new booking."""
        try:
            if booking_details.get("type") == "flight":
                result = create_flight_booking(
                    booking_details["flight_id"],
                    booking_details["passenger_details"]
                )
            elif booking_details.get("type") == "hotel":
                result = create_hotel_booking(
                    booking_details["hotel_id"],
                    booking_details["guest_details"]
                )
            else:
                return {"error": "Invalid booking type"}
            
            return result
            
        except Exception as e:
            return {"error": str(e)}

# Create global instance
booking_agent = BookingAgent()