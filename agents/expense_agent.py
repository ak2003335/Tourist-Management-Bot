#!/usr/bin/env python3
"""Expense Agent - Specialized agent for expense capture, classification, and reporting."""

import asyncio
from typing import Dict, Any, List
from datetime import datetime
import vertexai
from vertexai.generative_models import GenerativeModel
import os
from dotenv import load_dotenv

from tools.utility_tools import perform_receipt_ocr
from tools.database_tools import (
    save_expense,
    get_expense_summary,
    validate_policy_compliance
)

load_dotenv()

class ExpenseAgent:
    """Specialized agent for expense capture, classification, and reporting."""
    
    def __init__(self):
        # Initialize Vertex AI
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "lunar-nuance-485719-s5")
        vertexai.init(project=project_id)
        self.model = GenerativeModel("gemini-1.5-flash")
        
        self.system_instruction = """
        You are a specialized Expense Management Agent focused on travel expense processing.

        RESPONSIBILITIES:
        - Process receipt images using OCR for automatic expense extraction
        - Classify expenses into appropriate categories (flight, hotel, meals, transport, activities)
        - Validate expenses against corporate travel policies
        - Generate comprehensive expense reports and summaries
        - Flag policy violations and suggest corrections

        EXPENSE CATEGORIES:
        - flight: Airline tickets, baggage fees, seat upgrades
        - hotel: Accommodation costs, room service, hotel amenities
        - meals: Restaurant bills, room service, catering
        - transport: Taxis, rental cars, public transport, parking
        - activities: Tours, entertainment, business meetings
        - other: Miscellaneous travel-related expenses

        PROCESSING WORKFLOW:
        1. Extract expense data from receipt images using OCR
        2. Automatically categorize based on merchant and expense type
        3. Validate against corporate policy limits and rules
        4. Flag any policy violations with clear explanations
        5. Save expense records with proper classification
        6. Generate summaries and reports as requested

        POLICY COMPLIANCE:
        - Check expense amounts against policy limits
        - Verify merchant types are approved
        - Ensure proper documentation is available
        - Flag expenses requiring additional approval
        - Provide clear violation explanations and remediation steps
        """
    
    async def process_receipt(self, receipt_data: str, trip_id: str) -> Dict[str, Any]:
        """Process receipt using OCR and save expense."""
        try:
            # Extract expense data using OCR
            ocr_result = perform_receipt_ocr(receipt_data)
            
            # Create expense record
            expense = {
                "trip_id": trip_id,
                "amount": ocr_result.get("amount", 0),
                "category": ocr_result.get("category", "other"),
                "vendor": ocr_result.get("vendor", "Unknown"),
                "date": ocr_result.get("date", datetime.now().isoformat())
            }
            
            # Save expense
            save_result = save_expense(expense)
            
            return {
                "success": True,
                "expense_id": save_result["expense_id"],
                "ocr_data": ocr_result,
                "expense": expense
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    async def generate_expense_report(self, trip_id: str) -> Dict[str, Any]:
        """Generate comprehensive expense report."""
        try:
            summary = get_expense_summary(trip_id)
            return {
                "success": True,
                "report": summary
            }
        except Exception as e:
            return {"error": str(e)}

# Create global instance
expense_agent = ExpenseAgent()