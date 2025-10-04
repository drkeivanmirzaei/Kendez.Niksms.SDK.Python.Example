"""
Simple example: Send Group SMS
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient

# Configuration
API_KEY = "your_api_key_here"
SENDER_NUMBER = "10008663"
RECIPIENT_NUMBER = "09123456789"

# Create client
client = NiksmsRestClient(api_key=API_KEY)

# Prepare recipients
recipients = [
    {"phone": RECIPIENT_NUMBER, "message": "Message 1"},
    {"phone": RECIPIENT_NUMBER, "message": "Message 2"}
]

# Send group SMS
result = client.send_group(
    sender_number=SENDER_NUMBER,
    message="Group message",
    recipients=recipients
)

print(f"Group SMS sent successfully!")
print(f"Result: {result}")
