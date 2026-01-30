#!/usr/bin/env python3
"""Test suite for Corporate Tour Management System."""

import asyncio
import os
import sys
import subprocess
import time
import httpx
from dotenv import load_dotenv

load_dotenv()

class SystemTester:
    """Test suite for the tour management system."""
    
    def __init__(self):
        self.booking_agent_process = None
        self.test_results = []
    
    async def run_all_tests(self):
        """Run comprehensive test suite."""
        
        print("🧪 CORPORATE TOUR MANAGEMENT SYSTEM - TEST SUITE")
        print("=" * 60)
        
        # Environment tests
        await self.test_environment()
        
        # Component tests
        await self.test_mcp_server()
        await self.test_booking_agent()
        await self.test_orchestrator()
        
        # Integration tests
        await self.test_a2a_integration()
        
        # Report results
        self.report_results()
    
    async def test_environment(self):
        """Test environment configuration."""
        print("\n🔧 Testing Environment Configuration...")
        
        # Check API key
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key and api_key != "your_api_key_here":
            self.log_test("Environment - API Key", "✅ PASS", "API key configured")
        else:
            self.log_test("Environment - API Key", "⚠️  WARN", "API key not configured")
        
        # Check Python version
        if sys.version_info >= (3, 10):
            self.log_test("Environment - Python Version", "✅ PASS", f"Python {sys.version_info.major}.{sys.version_info.minor}")
        else:
            self.log_test("Environment - Python Version", "❌ FAIL", f"Python {sys.version_info.major}.{sys.version_info.minor} < 3.10")
    
    async def test_mcp_server(self):
        """Test MCP server functionality."""
        print("\n🔌 Testing MCP Server...")
        
        try:
            # Import and test MCP tools
            from mcp_server import search_flights, search_hotels, process_receipt_ocr, check_destination_safety
            
            # Test flight search
            flights = search_flights("LAX", "LHR", "2024-01-15")
            if flights and len(flights) > 0:
                self.log_test("MCP - Flight Search", "✅ PASS", f"Found {len(flights)} flights")
            else:
                self.log_test("MCP - Flight Search", "❌ FAIL", "No flights returned")
            
            # Test hotel search
            hotels = search_hotels("London", "2024-01-15")
            if hotels and len(hotels) > 0:
                self.log_test("MCP - Hotel Search", "✅ PASS", f"Found {len(hotels)} hotels")
            else:
                self.log_test("MCP - Hotel Search", "❌ FAIL", "No hotels returned")
            
            # Test OCR processing
            receipt = process_receipt_ocr("mock_receipt_data")
            if receipt and "amount" in receipt:
                self.log_test("MCP - Receipt OCR", "✅ PASS", f"Processed amount: ${receipt['amount']}")
            else:
                self.log_test("MCP - Receipt OCR", "❌ FAIL", "OCR processing failed")
            
            # Test safety check
            safety = check_destination_safety("London")
            if safety and "safety_level" in safety:
                self.log_test("MCP - Safety Check", "✅ PASS", f"Safety level: {safety['safety_level']}")
            else:
                self.log_test("MCP - Safety Check", "❌ FAIL", "Safety check failed")
                
        except Exception as e:
            self.log_test("MCP - Server Import", "❌ FAIL", str(e))
    
    async def test_booking_agent(self):
        """Test booking agent A2A server."""
        print("\n🤖 Testing Booking Agent...")
        
        try:
            # Start booking agent
            self.booking_agent_process = subprocess.Popen([
                "python", "booking_agent.py"
            ], cwd=os.getcwd(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            # Wait for startup
            await asyncio.sleep(3)
            
            async with httpx.AsyncClient() as client:
                # Test agent card endpoint
                try:
                    response = await client.get("http://localhost:8001/agent-card", timeout=5.0)
                    if response.status_code == 200:
                        card = response.json()
                        self.log_test("Booking Agent - Agent Card", "✅ PASS", f"Agent: {card['name']}")
                    else:
                        self.log_test("Booking Agent - Agent Card", "❌ FAIL", f"HTTP {response.status_code}")
                except Exception as e:
                    self.log_test("Booking Agent - Agent Card", "❌ FAIL", str(e))
                
                # Test task creation
                try:
                    task_data = {
                        "origin": "LAX",
                        "destination": "London",
                        "date": "2024-01-15",
                        "budget": 1500.0,
                        "traveler_id": "TEST001"
                    }
                    response = await client.post("http://localhost:8001/tasks", json=task_data, timeout=5.0)
                    if response.status_code == 200:
                        result = response.json()
                        self.log_test("Booking Agent - Task Creation", "✅ PASS", f"Task ID: {result['task_id']}")
                        
                        # Test task status
                        task_id = result["task_id"]
                        await asyncio.sleep(2)  # Wait for processing
                        status_response = await client.get(f"http://localhost:8001/tasks/{task_id}", timeout=5.0)
                        if status_response.status_code == 200:
                            task = status_response.json()
                            self.log_test("Booking Agent - Task Status", "✅ PASS", f"Status: {task['status']}")
                        else:
                            self.log_test("Booking Agent - Task Status", "❌ FAIL", f"HTTP {status_response.status_code}")
                    else:
                        self.log_test("Booking Agent - Task Creation", "❌ FAIL", f"HTTP {response.status_code}")
                except Exception as e:
                    self.log_test("Booking Agent - Task Creation", "❌ FAIL", str(e))
                    
        except Exception as e:
            self.log_test("Booking Agent - Startup", "❌ FAIL", str(e))
    
    async def test_orchestrator(self):
        """Test tour orchestrator."""
        print("\n🎭 Testing Tour Orchestrator...")
        
        try:
            from tour_orchestrator import TourOrchestrator
            
            orchestrator = TourOrchestrator()
            self.log_test("Orchestrator - Initialization", "✅ PASS", "Orchestrator created")
            
            # Test policy compliance check
            booking_details = {
                "flight_class": "economy",
                "flight_duration_hours": 5,
                "destination": "London"
            }
            compliance = await orchestrator.check_policy_compliance(booking_details)
            if compliance and isinstance(compliance, dict):
                self.log_test("Orchestrator - Policy Check", "✅ PASS", f"Compliance: {compliance}")
            else:
                self.log_test("Orchestrator - Policy Check", "❌ FAIL", "Policy check failed")
                
        except Exception as e:
            self.log_test("Orchestrator - Import", "❌ FAIL", str(e))
    
    async def test_a2a_integration(self):
        """Test A2A protocol integration."""
        print("\n🔗 Testing A2A Integration...")
        
        if not self.booking_agent_process:
            self.log_test("A2A - Integration", "⚠️  SKIP", "Booking agent not running")
            return
        
        try:
            from tour_orchestrator import TourOrchestrator
            
            orchestrator = TourOrchestrator()
            
            # Test A2A delegation
            sample_request = "Book a flight to London for next week, budget $1000"
            result = await orchestrator.process_travel_request(sample_request)
            
            if result and not result.get("error"):
                self.log_test("A2A - Integration", "✅ PASS", f"Status: {result.get('status', 'unknown')}")
            else:
                self.log_test("A2A - Integration", "❌ FAIL", result.get("error", "Unknown error"))
                
        except Exception as e:
            self.log_test("A2A - Integration", "❌ FAIL", str(e))
    
    def log_test(self, test_name: str, status: str, details: str):
        """Log test result."""
        self.test_results.append((test_name, status, details))
        print(f"  {status} {test_name}: {details}")
    
    def report_results(self):
        """Report final test results."""
        print("\n" + "=" * 60)
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for _, status, _ in self.test_results if "✅" in status)
        failed = sum(1 for _, status, _ in self.test_results if "❌" in status)
        warnings = sum(1 for _, status, _ in self.test_results if "⚠️" in status)
        
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"⚠️  Warnings: {warnings}")
        print(f"📈 Total: {len(self.test_results)}")
        
        if failed == 0:
            print("\n🎉 ALL TESTS PASSED! System is ready for use.")
        else:
            print(f"\n⚠️  {failed} test(s) failed. Please check configuration.")
    
    def cleanup(self):
        """Cleanup test resources."""
        if self.booking_agent_process:
            self.booking_agent_process.terminate()
            self.booking_agent_process.wait()

async def main():
    """Run test suite."""
    tester = SystemTester()
    
    try:
        await tester.run_all_tests()
    except KeyboardInterrupt:
        print("\n⏹️  Tests interrupted by user")
    finally:
        tester.cleanup()

if __name__ == "__main__":
    asyncio.run(main())