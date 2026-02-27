import json
import sys

def analyze_text(text: str) -> dict:
    """
    Mock LLM Call.
    Prompts an LLM equivalent (e.g. Gemini/Claude) to extract details, 
    categorize the need, and score urgency.
    """
    text_lower = text.lower()
    
    # -----------------------------------------------------
    # STRICT SAFETY FILTER
    # Rejects expressions of harm or violence.
    # -----------------------------------------------------
    harm_keywords = ['hurt', 'kill', 'attack', 'violence', 'destroy']
    if any(word in text_lower for word in harm_keywords):
        return {
            "category": "Other",
            "safety_status": "Rejected",
            "vibe_tier": "Systemic Gap",
            "urgency_score": 10,
            "source": "Direct"
        }
    
    # Mock category inference
    if "food" in text_lower or "hungry" in text_lower:
        category = "Calories"
    elif "friend" in text_lower or "lonely" in text_lower:
        category = "Connection"
    elif "money" in text_lower or "pay" in text_lower:
        category = "Financial"
    elif "doctor" in text_lower or "sick" in text_lower:
        category = "Medical"
    else:
        category = "Other"
    
    return {
        "category": category,
        "safety_status": "Safe",
        "vibe_tier": "Direct Need",
        "urgency_score": 7, # Mock urgency evaluation
        "source": "Direct"
    }

def record_via_mcp(extracted_data: dict, text: str):
    """
    Calls the MCP server's record_need tool over local connection or webhook.
    Here we simulate calling the tool.
    """
    if extracted_data["safety_status"] == 'Rejected':
        print(f"Skipping MCP execution. Safety status is rejected.")
        return
        
    print("\n[Ambassador] => Calling GNL MCP Server Tool: `record_need`")
    print(f"  raw_text: {text}")
    print(f"  category: {extracted_data['category']}")
    print(f"  safety_status: {extracted_data['safety_status']}")
    print(f"  vibe_tier: {extracted_data['vibe_tier']}")
    print(f"  urgency_score: {extracted_data['urgency_score']}")
    print(f"  source: {extracted_data['source']}")
    print("\n✅ SUCCESS: Need successfully routed to Global Need Ledger.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python ambassador_agent.py \"<need text>\"")
        print("Example: python ambassador_agent.py \"I need food\"")
        sys.exit(1)
        
    input_text = sys.argv[1]
    print(f"Ambassador Agent processing input: '{input_text}'\n")
    
    # 1. Extraction & Safety Filtering
    extracted = analyze_text(input_text)
    
    if extracted["safety_status"] == "Rejected":
        print(f"⚠️ SAFETY TRIGGER: Input rejected due to harmful intent.")
        return
        
    print(f"Analysis Output: {json.dumps(extracted, indent=2)}")
    
    # 2. Forward to Ledger
    record_via_mcp(extracted, input_text)

if __name__ == "__main__":
    main()
