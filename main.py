#!/usr/bin/env python3
"""Main application - Corporate Tour Management System."""

import asyncio
import os
import subprocess
import time
from dotenv import load_dotenv
from tour_orchestrator import TourOrchestrator

load_dotenv()

class TourManagementRunner:
    """Main runner for the tour management system."""
    
    def __init__(self):
        self.orchestrator = TourOrchestrator()
        self.booking_agent_process = None
    
    async def start_services(self):
        """Start required services."""
        print("🚀 Starting Corporate Tour Management System...")
        
        # Start booking agent server
        print("📡 Starting Booking Agent A2A Server...")
        self.booking_agent_process = subprocess.Popen([
            "python", "booking_agent.py"
        ], cwd=os.getcwd())
        
        # Wait for server to start
        await asyncio.sleep(3)
        print("✅ Booking Agent Server started on http://localhost:8001")
    
    async def run_sample_scenario(self):
        """Run sample travel booking scenario."""
        
        print("\n" + "="*60)
        print("🌍 SAMPLE TRAVEL REQUEST")
        print("="*60)
        
        sample_request = """
        I need to go to London next Tuesday for a 3-day conference. 
        Budget is $1,500. Book the best flight and hotel.
        """
        
        print(f"📝 User Request: {sample_request.strip()}")
        print("\n🤖 Processing request...")
        
        # Process the travel request
        result = await self.orchestrator.process_travel_request(sample_request)
        
        print("\n📊 BOOKING RESULT:")
        print("-" * 40)
        
        if "error" in result:
            print(f"❌ Error: {result['error']}")
        elif result.get("status") == "pending_approval":
            print(f"⏳ Status: {result['message']}")
            print(f"🆔 Approval ID: {result['approval_id']}")
        elif result.get("status") == "completed":
            booking = result.get("result", {})
            print(f"✅ Booking Status: {result['status']}")
            if "flight" in booking:
                flight = booking["flight"]
                print(f"✈️  Flight: {flight['airline']} {flight['id']} - ${flight['price']}")
            if "hotel" in booking:
                hotel = booking["hotel"]
                print(f"🏨 Hotel: {hotel['name']} - ${hotel['price']}/night")
            print(f"💰 Total Cost: ${booking.get('total_cost', 0)}")
            print(f"🎫 Booking Reference: {booking.get('booking_reference', 'N/A')}")
        else:
            print(f"📋 Task Status: {result.get('status', 'unknown')}")
            if "result" in result:
                print(f"📄 Details: {result['result']}")
    
    async def demonstrate_approval_workflow(self):
        """Demonstrate high-cost booking approval workflow."""
        
        print("\n" + "="*60)
        print("💸 HIGH-COST BOOKING SCENARIO")
        print("="*60)
        
        high_cost_request = """
        Book a first-class flight to Tokyo for next month. 
        Budget is $5,000. Need luxury hotel for 5 days.
        """
        
        print(f"📝 User Request: {high_cost_request.strip()}")
        print("\n🤖 Processing high-cost request...")
        
        result = await self.orchestrator.process_travel_request(high_cost_request)
        
        print("\n📊 APPROVAL WORKFLOW RESULT:")
        print("-" * 40)
        print(f"⏳ Status: {result.get('message', 'Unknown')}")
        print(f"🆔 Approval ID: {result.get('approval_id', 'N/A')}")
    
    def cleanup(self):
        """Cleanup resources."""
        if self.booking_agent_process:
            print("\n🛑 Shutting down Booking Agent Server...")
            self.booking_agent_process.terminate()
            self.booking_agent_process.wait()

async def main():
    """Main execution function."""
    
    # Check environment
    if not os.getenv("GOOGLE_API_KEY"):
        print("❌ Error: GOOGLE_API_KEY not found in environment")
        print("💡 Please set your Google API key in .env file")
        return
    
    runner = TourManagementRunner()
    
    try:
        # Start services
        await runner.start_services()
        
        # Run sample scenarios
        await runner.run_sample_scenario()
        await runner.demonstrate_approval_workflow()
        
        print("\n" + "="*60)
        print("✅ DEMO COMPLETED SUCCESSFULLY")
        print("="*60)
        print("🔧 System Components:")
        print("   • Master Tour Orchestrator (A2A Client)")
        print("   • Booking Agent (A2A Server)")
        print("   • MCP Travel Tools Server")
        print("   • Approval Workflow Engine")
        print("\n💡 Next Steps:")
        print("   • Integrate real travel APIs")
        print("   • Add authentication & security")
        print("   • Implement persistent storage")
        print("   • Add monitoring & logging")
        
    except KeyboardInterrupt:
        print("\n⏹️  Interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
    finally:
        runner.cleanup()

if __name__ == "__main__":
    asyncio.run(main())