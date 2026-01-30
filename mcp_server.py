#!/usr/bin/env python3
"""MCP Server for travel booking tools."""

import asyncio
from datetime import datetime, timedelta
from typing import List, Dict, Any
from fastmcp import FastMCP

# Mock travel database
MOCK_FLIGHTS = [
    {"id": "BA123", "airline": "British Airways", "origin": "LAX", "dest": "LHR", "price": 850, "duration": "11h 30m"},
    {"id": "VS456", "airline": "Virgin Atlantic", "origin": "LAX", "dest": "LHR", "price": 920, "duration": "11h 15m"},
    {"id": "AA789", "airline": "American Airlines", "origin": "JFK", "dest": "LHR", "price": 780, "duration": "7h 45m"},
]

MOCK_HOTELS = [
    {"id": "HTL001", "name": "London Marriott", "city": "London", "price": 280, "rating": 4.5},
    {"id": "HTL002", "name": "Premier Inn", "city": "London", "price": 120, "rating": 4.0},
    {"id": "HTL003", "name": "The Savoy", "city": "London", "price": 650, "rating": 5.0},
]

mcp = FastMCP("Travel Booking MCP")

@mcp.tool()
def search_flights(origin: str, dest: str, date: str) -> List[Dict[str, Any]]:
    """Search for flights between origin and destination."""
    results = [f for f in MOCK_FLIGHTS if f["origin"].upper() == origin.upper() and f["dest"].upper() == dest.upper()]
    return results[:3]  # Return top 3 results

@mcp.tool()
def search_hotels(city: str, date: str) -> List[Dict[str, Any]]:
    """Search for hotels in a city."""
    results = [h for h in MOCK_HOTELS if h["city"].lower() == city.lower()]
    return results[:3]  # Return top 3 results

@mcp.tool()
def process_receipt_ocr(receipt_data: str) -> Dict[str, Any]:
    """Process receipt metadata using OCR simulation."""
    # Mock OCR processing
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "amount": 45.67,
        "vendor": "Airport Cafe",
        "category": "meals"
    }

@mcp.tool()
def check_destination_safety(destination: str) -> Dict[str, Any]:
    """Check safety status for destination (Duty of Care)."""
    # Mock safety data
    safety_levels = {"London": "LOW", "Paris": "LOW", "Cairo": "MEDIUM", "Baghdad": "HIGH"}
    return {
        "destination": destination,
        "safety_level": safety_levels.get(destination, "UNKNOWN"),
        "last_updated": datetime.now().isoformat()
    }

if __name__ == "__main__":
    mcp.run()