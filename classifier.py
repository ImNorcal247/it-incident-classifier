import anthropic
import json
from datetime import datetime

import os
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
SYSTEM_PROMPT = """You are an expert IT incident classifier with 10+ years of enterprise IT operations experience.

When given an incident description, classify it and return ONLY a JSON object with this exact structure:
{
    "category": "",
    "subcategory": "",
    "priority": "",
    "assigned_team": "",
    "estimated_resolution_time": "",
    "similar_incidents": [],
    "immediate_actions": [],
    "escalate_if": ""
}

Category options: Network, Security, Hardware, Software, Email, Access Management, Data, Telephony, Other
Priority options: Critical, High, Medium, Low

Priority guidelines:
- Critical: Business stopped, revenue impact, security breach, 50+ users affected
- High: Major function degraded, 10-50 users affected
- Medium: Single user or non-critical system affected
- Low: Cosmetic issue, workaround available

Examples:

User: "No one in the office can access the internet or internal systems"
Output: {
    "category": "Network",
    "subcategory": "Total Outage",
    "priority": "Critical",
    "assigned_team": "Network Operations",
    "estimated_resolution_time": "1-4 hours",
    "similar_incidents": ["ISP outage", "Core switch failure", "Firewall misconfiguration"],
    "immediate_actions": ["Check ISP status page", "Verify core switch uptime", "Check firewall logs", "Initiate incident bridge"],
    "escalate_if": "Not resolved within 30 minutes or if core infrastructure confirmed down"
}

User: "One user can't log into Salesforce"
Output: {
    "category": "Access Management",
    "subcategory": "Application Login Failure",
    "priority": "Low",
    "assigned_team": "Desktop Support",
    "estimated_resolution_time": "30 minutes",
    "similar_incidents": ["Expired password", "MFA token issue", "Account lockout"],
    "immediate_actions": ["Verify account status in Salesforce admin", "Check if MFA is configured", "Reset password if needed"],
    "escalate_if": "Multiple users reporting same issue with Salesforce"
}"""

def classify_incident(description, context=""):
    full_input = description
    if context:
        full_input = f"Incident: {description}\n\nAdditional context: {context}"
    
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": full_input}]
    )
    raw = message.content[0].text
    start = raw.find("{")
    end = raw.rfind("}") + 1
    json_str = raw[start:end]
    return json.loads(json_str)

def display_classification(description, result):
    print("\n" + "="*60)
    print(f"INCIDENT: {description}")
    print("="*60)
    print(f"  Category:     {result['category']} → {result['subcategory']}")
    print(f"  Priority:     {result['priority']}")
    print(f"  Assigned To:  {result['assigned_team']}")
    print(f"  ERT:          {result['estimated_resolution_time']}")
    print(f"\n  Immediate Actions:")
    for i, action in enumerate(result['immediate_actions'], 1):
        print(f"    {i}. {action}")
    print(f"\n  Similar Incidents: {', '.join(result['similar_incidents'])}")
    print(f"\n  Escalate If: {result['escalate_if']}")
    print(f"\n  Classified: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

def main():
    print("\n🔧 IT Incident Classifier")
    print("Powered by Claude — Type 'quit' to exit\n")
    
    test_incidents = [
        "The entire Las Vegas office has no internet and can't reach any internal systems",
        "A user is getting a blue screen of death every time they open Excel",
        "Someone received a suspicious email asking for their network credentials",
        "The VP of Sales can't connect to the VPN from her home office"
    ]
    
    print("Running sample incidents...\n")
    for incident in test_incidents:
        result = classify_incident(incident)
        display_classification(incident, result)
    
    print("\n" + "="*60)
    print("Now try your own incidents:")
    print("="*60)
    
    while True:
        user_input = input("\nDescribe an incident (or 'quit'): ")
        if user_input.lower() == "quit":
            break
        context = input("Any additional context? (press Enter to skip): ")
        result = classify_incident(user_input, context)
        display_classification(user_input, result)

   

if __name__ == "__main__":
    main()