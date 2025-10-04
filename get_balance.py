"""
Simple example: Get Account Balance
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient

# Configuration
API_KEY = "your_api_key_here"

# Create client
client = NiksmsRestClient(api_key=API_KEY)

# Get balance
result = client.get_credit()

print(f"Account Balance:")
print(f"Result: {result}")
