"""
Simple example: Send Single SMS
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient

# Configuration
API_KEY = "your_api_key_here"
SENDER_NUMBER = "10008663"
RECIPIENT_NUMBER = "09123456789"
MESSAGE = "Hello from NikSms SDK!"

# Create client
client = NiksmsRestClient(api_key=API_KEY)

# Send SMS
result = client.send_single(
    sender_number=SENDER_NUMBER,
    phone=RECIPIENT_NUMBER,
    message=MESSAGE
)

print(f"SMS sent successfully!")
print(f"Result: {result}")
