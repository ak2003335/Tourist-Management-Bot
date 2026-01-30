#!/usr/bin/env python3
"""Tour Orchestrator - Master Agent with A2A Client capabilities."""

import asyncio
import json
from typing import Dict, Any, Optional
import httpx
from datetime import datetime, timedelta
import vertexai
from vertexai.generative_models import GenerativeModel
import os
from dotenv import load_dotenv

load_dotenv()

class TourOrchestrator:
    """Master Tour Agent with A2A delegation capabilities."""
    
    def __init__(self):
        # Initialize Vertex AI
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "lunar-nuance-485719-s5")
        vertexai.init(project=project_id)
        
        self.model = GenerativeModel("gemini-1.5-flash")
        self.booking_agent_url = "http://localhost:8001"
        self.approval_threshold = 2000.0
        
        self.system_instruction = """
        You are the Chief Tour Orchestrator for corporate travel management.
        
        POLICIES:
        - No first-class flights for trips under 6 hours
        - Bookings over $2,000 require approval delegation
        - Always check destination safety before booking
        - Enforce budget limits strictly
        
        Use A2A protocol to delegate bookings to specialized agents.
        """
    
    async def process_travel_request(self, user_request: str) -> Dict[str, Any]:
        """Process travel request with A2A delegation."""
        
        # Parse request using LLM
        parsed_request = await self._parse_travel_request(user_request)
        
        # Check if high-cost booking requires approval
        if parsed_request.get("estimated_cost", 0) > self.approval_threshold:
            return await self._handle_approval_workflow(parsed_request)
        
        # Delegate to booking agent via A2A
        return await self._delegate_booking(parsed_request)
    
    async def _parse_travel_request(self, request: str) -> Dict[str, Any]:
        """Parse natural language travel request."""
        
        prompt = f"""
        Parse this travel request and extract structured data:
        "{request}"
        
        Return JSON with: origin, destination, date, budget, duration_days, traveler_preferences
        """
        
        response = await self.model.generate_content_async(prompt)
        
        # Mock parsing for demo
        return {
            "origin": "LAX",
            "destination": "London",
            "date": (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d"),
            "budget": 1500.0,
            "duration_days": 3,
            "traveler_id": "EMP001"
        }
    
    async def _delegate_booking(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Delegate booking to specialized agent via A2A."""
        
        try:
            async with httpx.AsyncClient() as client:
                # Discover booking agent
                agent_card_response = await client.get(f"{self.booking_agent_url}/agent-card")
                agent_card = agent_card_response.json()
                
                # Create booking task
                task_response = await client.post(
                    f"{self.booking_agent_url}/tasks",
                    json=request
                )
                task_data = task_response.json()
                task_id = task_data["task_id"]
                
                # Poll for completion
                return await self._poll_task_completion(task_id)
                
        except Exception as e:
            return {"error": f"A2A delegation failed: {str(e)}"}
    
    async def _poll_task_completion(self, task_id: str, max_attempts: int = 10) -> Dict[str, Any]:
        """Poll task status until completion."""
        
        async with httpx.AsyncClient() as client:
            for attempt in range(max_attempts):
                try:
                    response = await client.get(f"{self.booking_agent_url}/tasks/{task_id}")
                    task = response.json()
                    
                    if task["status"] in ["completed", "failed"]:
                        return task
                    
                    await asyncio.sleep(1)  # Wait 1 second between polls
                    
                except Exception as e:
                    continue
        
        return {"error": "Task polling timeout"}
    
    async def _handle_approval_workflow(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Handle high-cost booking approval workflow."""
        
        # Mock approval logic
        return {
            "status": "pending_approval",
            "message": f"Booking requires approval (${request.get('budget', 0)} > ${self.approval_threshold})",
            "approval_id": f"APV_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "request": request
        }
    
    async def check_policy_compliance(self, booking_details: Dict[str, Any]) -> Dict[str, bool]:
        """Check corporate travel policy compliance."""
        
        compliance = {
            "budget_compliant": True,
            "class_compliant": True,
            "destination_safe": True
        }
        
        # Mock policy checks
        if booking_details.get("flight_class") == "first" and booking_details.get("flight_duration_hours", 0) < 6:
            compliance["class_compliant"] = False
        
        return compliance

# Approval Agent (simplified)
class ApprovalAgent:
    """Handles approval workflow for high-cost bookings."""
    
    def __init__(self):
        self.pending_approvals = {}
    
    async def request_approval(self, booking_request: Dict[str, Any]) -> str:
        """Submit booking for approval."""
        approval_id = f"APV_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.pending_approvals[approval_id] = {
            "request": booking_request,
            "status": "pending",
            "submitted_at": datetime.now().isoformat()
        }
        return approval_id
    
    async def process_approval(self, approval_id: str, approved: bool) -> Dict[str, Any]:
        """Process approval decision."""
        if approval_id not in self.pending_approvals:
            return {"error": "Approval not found"}
        
        self.pending_approvals[approval_id]["status"] = "approved" if approved else "rejected"
        return self.pending_approvals[approval_id]