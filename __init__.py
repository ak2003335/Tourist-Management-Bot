"""
Tourist Management Bot

Autonomous travel lifecycle management system for high-value travelers.
Built with Google's Agent Development Kit (ADK).

Features:
- Trip discovery and itinerary planning
- Booking and modification of flights, hotels, tours, and ground transport
- Real-time, in-trip support and disruption handling
- Expense capture, classification, and reporting
- Policy compliance and proactive management

Usage:
    python main.py

Requirements:
    - Google API key configured in .env file
    - Python 3.8+
    - Dependencies from requirements.txt
"""

__version__ = "1.0.0"
__author__ = "Tourist Management Bot Team"

from .core.tourist_agent import tourist_management_agent
from .agents.booking_agent import booking_agent
from .agents.expense_agent import expense_agent
from .agents.disruption_agent import disruption_agent

__all__ = [
    "tourist_management_agent",
    "booking_agent", 
    "expense_agent",
    "disruption_agent"
]