"""
Simple example: Send Single SMS with Error Handling
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient

# Configuration
API_KEY = "your_api_key_here"  # Replace with your actual API key
SENDER_NUMBER = "10008663"
RECIPIENT_NUMBER = "09123456789"
MESSAGE = "Hello from NikSms SDK!"

try:
    # Create client
    client = NiksmsRestClient(api_key=API_KEY)
    
    # Send SMS
    result = client.send_single(
        sender_number=SENDER_NUMBER,
        phone=RECIPIENT_NUMBER,
        message=MESSAGE
    )
    
    print("SMS sent successfully!")
    print(f"Result: {result}")
    
except Exception as e:
    print(f"Error: {e}")
    print("\nMake sure to:")
    print("1. Replace 'your_api_key_here' with your actual API key")
    print("2. Check your internet connection")
    print("3. Verify your API key is correct")
