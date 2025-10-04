"""
Simple example: Send OTP SMS
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient

# Configuration
API_KEY = "your_api_key_here"
SENDER_NUMBER = "10008663"
RECIPIENT_NUMBER = "09123456789"
OTP_CODE = "123456"

# Create client
client = NiksmsRestClient(api_key=API_KEY)

# Send OTP
result = client.send_otp(
    sender_number=SENDER_NUMBER,
    phone=RECIPIENT_NUMBER,
    message=f"Your OTP code is: {OTP_CODE}"
)

print(f"OTP sent successfully!")
print(f"Result: {result}")
