"""
Test script to verify AI-powered contractor search is working
Run this from the backend directory: python test_ai_search.py
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check if API key is set
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ ERROR: GEMINI_API_KEY not found in .env file")
    print("Please add: GEMINI_API_KEY=your_api_key_here")
    sys.exit(1)

print(f"✅ GEMINI_API_KEY found: {api_key[:10]}...")

# Try to import and test Gemini service
try:
    from services.gemini_service import get_gemini_service
    
    gemini_service = get_gemini_service()
    
    if gemini_service.is_available():
        print("✅ Gemini service is available")
        print(f"   Model: {gemini_service.model_name}")
        
        # Test a simple query
        print("\n🔍 Testing AI search...")
        test_prompt = "Find 2 licensed General Contractor businesses in Newark, New Jersey. Return as JSON array with name, address, phone."
        
        result = gemini_service.generate_text(
            test_prompt,
            temperature=0.3,
            max_output_tokens=1024
        )
        
        if result.get("success"):
            print("✅ AI search test successful!")
            print(f"   Response preview: {result.get('text', '')[:200]}...")
        else:
            print(f"❌ AI search test failed: {result.get('error')}")
    else:
        print("❌ Gemini service is not available")
        print("   Check your API key and SDK installation")
        
except ImportError as e:
    print(f"❌ Failed to import Gemini service: {str(e)}")
    print("   Install with: pip install google-generativeai")
except Exception as e:
    print(f"❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()

# Test the contractor intelligence agent
print("\n" + "="*50)
print("Testing Contractor Intelligence Agent...")
print("="*50)

try:
    from agents.contractor_intelligence_agent import ContractorIntelligenceAgent
    
    agent = ContractorIntelligenceAgent()
    
    print(f"✅ Agent initialized")
    print(f"   AI Enabled: {agent.ai_enabled}")
    
    if agent.ai_enabled:
        print("\n🔍 Testing contractor search...")
        search_data = {
            "state": "New Jersey",
            "contractor_type": "General Contractor",
            "location": "Newark, NJ",
            "radius": 25
        }
        
        result = agent.search_contractors(search_data)
        
        if result.get("success"):
            data = result.get("data", {})
            contractors = data.get("contractors", [])
            data_source = data.get("data_source", "unknown")
            
            print(f"✅ Search successful!")
            print(f"   Data source: {data_source}")
            print(f"   Contractors found: {len(contractors)}")
            
            if contractors:
                print(f"\n   First contractor: {contractors[0].get('name', 'N/A')}")
        else:
            print(f"❌ Search failed: {result.get('message')}")
    else:
        print("⚠️  AI is not enabled. Check logs above for details.")
        
except Exception as e:
    print(f"❌ Error testing agent: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "="*50)
print("Test complete!")
print("="*50)

