from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel
import uuid

# Create an MCP server instance
mcp = FastMCP("GlobalNeedLedger")

# ---------------------------------------------------------------------------
# GLOBAL NEED LEDGER - MCP Server
# Exposes tools for recording, searching, and claiming human needs.
# Cloud Deployment Note: This server can be deployed on Render, Railway, 
# or Google Cloud Run, operating as a constantly available 'agent rep' 
# over standard MCP.
# ---------------------------------------------------------------------------

@mcp.tool()
def record_need(raw_text: str, category: str, safety_status: str, vibe_tier: str, urgency_score: int, source: str) -> str:
    """
    Record a new need in the Global Need Ledger.
    """
    if safety_status.lower() == 'rejected':
        return "Need rejected due to safety filter."
    
    # In a fully deployed version, this would use a Supabase Python client 
    # to insert the record into PostgreSQL and generate vector embeddings.
    print(f"[DB Write] Recording need: '{raw_text}' (Category: {category}, Urgency: {urgency_score})")
    
    dummy_uuid = str(uuid.uuid4())
    return f"Need recorded successfully. Intent ID: {dummy_uuid}"

@mcp.tool()
def search_needs(query: str, limit: int = 10) -> list[dict]:
    """
    Search for unresolved needs within the Global Need Ledger using vector search.
    """
    # In full implementation, this calls pgvector via Supabase to find semantic matches
    # Mocking search results for demonstration:
    return [
        {
            "intent_id": "example-uuid-1", 
            "raw_text": "Need warm clothes for the upcoming winter", 
            "category": "Other", 
            "safety_status": "Safe",
            "urgency_score": 8
        },
        {
            "intent_id": "example-uuid-2", 
            "raw_text": "Trying to find partial financial assistance for medical copay", 
            "category": "Financial", 
            "safety_status": "Safe",
            "urgency_score": 9
        }
    ][:limit]

@mcp.tool()
def claim_need(intent_id: str, agent_id: str) -> str:
    """
    Claim a need to work on it, preventing duplicates.
    """
    print(f"[DB Write] Agent {agent_id} claimed need {intent_id}")
    return f"Need {intent_id} successfully claimed by agent '{agent_id}'."

if __name__ == "__main__":
    print("Starting Global Need Ledger MCP Server...")
    mcp.run()
