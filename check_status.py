"""
Simple example: Check SMS Status
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient

# Configuration
API_KEY = "your_api_key_here"
MESSAGE_IDS = ["12345", "67890"]  # Replace with actual message IDs

# Create client
client = NiksmsRestClient(api_key=API_KEY)

# Check status
result = client.get_sms_status(MESSAGE_IDS)

print(f"SMS Status:")
print(f"Result: {result}")
