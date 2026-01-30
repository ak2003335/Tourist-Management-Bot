from typing import Dict, List, Any, Optional
import json
import uuid
from datetime import datetime, timezone
import base64

def perform_receipt_ocr(receipt_image_data: str) -> Dict[str, Any]:
    """Perform OCR on receipt image for expense extraction"""
    # Simulate OCR processing
    # In real implementation, this would use actual OCR service
    
    extracted_data = {
        "merchant_name": "Grand Hotel Restaurant",
        "date": "2026-01-25",
        "time": "19:30",
        "amount": 85.50,  # Changed from total_amount to amount
        "currency": "USD",
        "category": "meals",  # Added category
        "vendor": "Grand Hotel Restaurant",  # Added vendor
        "items": [
            {"description": "Dinner for 2", "amount": 75.00},
            {"description": "Service charge", "amount": 7.50},
            {"description": "Tax", "amount": 3.00}
        ],
        "payment_method": "Credit Card",
        "confidence_score": 0.95
    }
    
    return extracted_data  # Return extracted_data directly

def get_flight_status(flight_number: str, date: Optional[str] = None) -> Dict[str, Any]:
    """Retrieve real-time flight status and alerts"""
    # Simulate flight status API response
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    status_data = {
        "flight_number": flight_number,
        "date": date,
        "status": "On Time",
        "scheduled_departure": f"{date}T08:00:00Z",
        "actual_departure": f"{date}T08:05:00Z",
        "scheduled_arrival": f"{date}T12:00:00Z",
        "estimated_arrival": f"{date}T12:10:00Z",
        "gate": "A12",
        "terminal": "1",
        "aircraft": "Boeing 737-800",
        "delay_minutes": 10,
        "delay_reason": "Air traffic control"
    }
    
    alerts = []
    if status_data["delay_minutes"] > 0:
        alerts.append({
            "type": "delay",
            "message": f"Flight delayed by {status_data['delay_minutes']} minutes",
            "severity": "medium"
        })
    
    return {
        "flight_status": status_data,
        "alerts": alerts,
        "last_updated": datetime.now(timezone.utc).isoformat()
    }

def normalize_datetime(
    date_string: str,
    source_timezone: str,
    target_timezone: str = "UTC"
) -> Dict[str, Any]:
    """Normalize dates and times with full time-zone awareness"""
    try:
        # Parse the input date string
        dt = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        
        # Convert to target timezone
        # In real implementation, use proper timezone libraries like pytz
        normalized_dt = dt.replace(tzinfo=timezone.utc)
        
        return {
            "success": True,
            "original_datetime": date_string,
            "source_timezone": source_timezone,
            "target_timezone": target_timezone,
            "normalized_datetime": normalized_dt.isoformat(),
            "unix_timestamp": int(normalized_dt.timestamp())
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "original_datetime": date_string
        }

def get_current_system_time() -> Dict[str, Any]:
    """Get current system time with timezone information"""
    now = datetime.now(timezone.utc)
    
    return {
        "current_time": now.isoformat(),
        "unix_timestamp": int(now.timestamp()),
        "timezone": "UTC",
        "formatted_time": now.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "date_only": now.strftime("%Y-%m-%d")
    }

def validate_schedule_availability(
    start_time: str,
    end_time: str,
    existing_bookings: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """Validate scheduling against existing bookings"""
    conflicts = []
    
    start_dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
    end_dt = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
    
    for booking in existing_bookings:
        booking_start = datetime.fromisoformat(booking["start_time"].replace('Z', '+00:00'))
        booking_end = datetime.fromisoformat(booking["end_time"].replace('Z', '+00:00'))
        
        # Check for overlap
        if (start_dt < booking_end and end_dt > booking_start):
            conflicts.append({
                "booking_id": booking.get("id"),
                "conflict_type": "time_overlap",
                "existing_booking": booking
            })
    
    return {
        "available": len(conflicts) == 0,
        "conflicts": conflicts,
        "requested_start": start_time,
        "requested_end": end_time
    }

def generate_travel_alerts(trip_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate proactive travel alerts based on trip data"""
    alerts = []
    
    # Weather alert simulation
    alerts.append({
        "type": "weather",
        "severity": "low",
        "message": "Light rain expected at destination on arrival day",
        "action_required": False,
        "details": {
            "location": trip_data.get("destination"),
            "forecast": "Light rain, 15°C"
        }
    })
    
    # Document reminder
    alerts.append({
        "type": "document_reminder",
        "severity": "medium", 
        "message": "Ensure passport is valid for at least 6 months",
        "action_required": True,
        "details": {
            "document_type": "passport",
            "requirement": "6 months validity"
        }
    })
    
    return alerts