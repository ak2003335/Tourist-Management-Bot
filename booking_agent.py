#!/usr/bin/env python3
"""Booking Agent - A2A Server for flight and hotel bookings."""

import asyncio
import json
from typing import Dict, Any, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
from datetime import datetime

# A2A Protocol Models
class AgentCard(BaseModel):
    agent_id: str
    name: str
    description: str
    capabilities: List[str]
    endpoint: str

class Task(BaseModel):
    task_id: str
    agent_id: str
    request: Dict[str, Any]
    status: str = "submitted"  # submitted -> working -> completed -> failed
    result: Dict[str, Any] = {}

class BookingRequest(BaseModel):
    origin: str
    destination: str
    date: str
    budget: float
    traveler_id: str

app = FastAPI(title="Booking Agent A2A Server")

# Agent Card Definition
AGENT_CARD = AgentCard(
    agent_id="booking-agent-001",
    name="Flight & Hotel Booking Agent",
    description="Specialized agent for searching and booking flights and hotels",
    capabilities=["flight_search", "hotel_search", "booking_validation"],
    endpoint="http://localhost:8001"
)

# Task storage
tasks: Dict[str, Task] = {}

@app.get("/agent-card")
async def get_agent_card():
    """Return agent capabilities card."""
    return AGENT_CARD

@app.post("/tasks")
async def create_task(request: BookingRequest):
    """Create a new booking task."""
    task_id = f"task_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    task = Task(
        task_id=task_id,
        agent_id=AGENT_CARD.agent_id,
        request=request.dict()
    )
    
    tasks[task_id] = task
    
    # Start processing asynchronously
    asyncio.create_task(process_booking_task(task_id))
    
    return {"task_id": task_id, "status": "submitted"}

@app.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    """Get task status and results."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return tasks[task_id]

async def process_booking_task(task_id: str):
    """Process booking task using MCP tools."""
    task = tasks[task_id]
    task.status = "working"
    
    try:
        request = task.request
        
        # Call MCP server for flight search
        async with httpx.AsyncClient() as client:
            # Mock MCP calls (in real implementation, use MCP client)
            flights = await mock_mcp_call("search_flights", {
                "origin": request["origin"],
                "dest": request["destination"],
                "date": request["date"]
            })
            
            hotels = await mock_mcp_call("search_hotels", {
                "city": request["destination"],
                "date": request["date"]
            })
        
        # Apply business logic
        best_flight = min(flights, key=lambda x: x["price"]) if flights else None
        best_hotel = min(hotels, key=lambda x: x["price"]) if hotels else None
        
        total_cost = (best_flight["price"] if best_flight else 0) + (best_hotel["price"] if best_hotel else 0) * 3
        
        # Check budget compliance
        if total_cost > request["budget"]:
            task.status = "failed"
            task.result = {"error": "Budget exceeded", "estimated_cost": total_cost}
        else:
            task.status = "completed"
            task.result = {
                "flight": best_flight,
                "hotel": best_hotel,
                "total_cost": total_cost,
                "booking_reference": f"BK{task_id[-6:]}"
            }
    
    except Exception as e:
        task.status = "failed"
        task.result = {"error": str(e)}

async def mock_mcp_call(tool_name: str, params: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Mock MCP tool calls."""
    if tool_name == "search_flights":
        return [
            {"id": "BA123", "airline": "British Airways", "origin": params["origin"], "dest": params["dest"], "price": 850},
            {"id": "VS456", "airline": "Virgin Atlantic", "origin": params["origin"], "dest": params["dest"], "price": 920}
        ]
    elif tool_name == "search_hotels":
        return [
            {"id": "HTL001", "name": "London Marriott", "city": params["city"], "price": 280},
            {"id": "HTL002", "name": "Premier Inn", "city": params["city"], "price": 120}
        ]
    return []

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)