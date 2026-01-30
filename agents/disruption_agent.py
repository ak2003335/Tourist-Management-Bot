#!/usr/bin/env python3
"""Disruption Agent - Specialized agent for real-time travel disruption handling and support."""

import asyncio
from typing import Dict, Any, List
from datetime import datetime
import vertexai
from vertexai.generative_models import GenerativeModel
import os
from dotenv import load_dotenv

from tools.utility_tools import (
    get_flight_status,
    generate_travel_alerts,
    get_current_system_time
)
from tools.inventory_tools import (
    query_flight_availability,
    modify_booking
)
from tools.database_tools import get_trip_state

load_dotenv()

class DisruptionAgent:
    """Specialized agent for real-time travel disruption handling and support."""
    
    def __init__(self):
        # Initialize Vertex AI
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "lunar-nuance-485719-s5")
        vertexai.init(project=project_id)
        self.model = GenerativeModel("gemini-1.5-flash")
        
        self.system_instruction = """
        You are a specialized Disruption Management Agent focused on real-time travel support.

        RESPONSIBILITIES:
        - Monitor flight status and travel conditions proactively
        - Handle travel disruptions with immediate response
        - Provide alternative solutions for delays, cancellations, and issues
        - Coordinate with other services (ground transport, hotels) during disruptions
        - Generate proactive travel alerts and recommendations

        DISRUPTION TYPES:
        - Flight delays and cancellations
        - Weather-related travel issues
        - Hotel overbooking or facility problems
        - Ground transportation delays
        - Document or visa issues
        - Health and safety concerns

        RESPONSE PROTOCOL:
        1. Detect disruption through monitoring or user report
        2. Assess impact on overall travel itinerary
        3. Generate 3 alternative solutions with trade-offs
        4. Coordinate dependent bookings (hotels, transport, meetings)
        5. Communicate changes clearly with timeline and costs
        6. Execute approved changes and update trip state

        PROACTIVE MONITORING:
        - Check flight status regularly for booked flights
        - Monitor weather conditions at destinations
        - Generate alerts for potential issues
        - Suggest preventive actions when possible

        COMMUNICATION STYLE:
        - Calm and reassuring during stressful situations
        - Clear explanation of options and trade-offs
        - Immediate action items and next steps
        - Transparent about costs and policy implications
        """
    
    async def handle_disruption(self, disruption_details: Dict[str, Any]) -> Dict[str, Any]:
        """Handle travel disruption with alternative solutions."""
        try:
            # Get current trip state
            trip_id = disruption_details.get("trip_id")
            trip_state = get_trip_state(trip_id) if trip_id else None
            
            # Check flight status if applicable
            if disruption_details.get("type") == "flight":
                flight_status = get_flight_status(
                    disruption_details.get("flight_number", "")
                )
            
            # Generate alternatives
            alternatives = []
            if disruption_details.get("type") == "flight":
                alt_flights = query_flight_availability(
                    disruption_details.get("origin", ""),
                    disruption_details.get("destination", ""),
                    disruption_details.get("date", "")
                )
                alternatives = alt_flights.get("flights", [])
            
            return {
                "success": True,
                "disruption_type": disruption_details.get("type"),
                "alternatives": alternatives[:3],  # Top 3 alternatives
                "trip_state": trip_state,
                "recommendations": self._generate_recommendations(disruption_details)
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    def _generate_recommendations(self, disruption_details: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on disruption type."""
        recommendations = []
        
        if disruption_details.get("type") == "flight":
            recommendations.extend([
                "Consider rebooking on next available flight",
                "Check if hotel booking needs extension",
                "Notify meeting attendees of potential delays"
            ])
        elif disruption_details.get("type") == "hotel":
            recommendations.extend([
                "Search for alternative accommodations nearby",
                "Check cancellation policies",
                "Consider upgrading to available room types"
            ])
        
        return recommendations

# Create global instance
disruption_agent = DisruptionAgent()