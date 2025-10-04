"""
Simple example: Using gRPC Client
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.grpc import NiksmsGrpcClient

# Configuration
API_KEY = "your_api_key_here"
SENDER_NUMBER = "10008663"
RECIPIENT_NUMBER = "09123456789"

# Create gRPC client
client = NiksmsGrpcClient(api_key=API_KEY)

# Send SMS via gRPC
result = client.send_single(
    sender_number=SENDER_NUMBER,
    phone=RECIPIENT_NUMBER,
    message="Hello from gRPC!"
)

print(f"SMS sent via gRPC!")
print(f"Result: {result}")

# Get balance via gRPC
balance = client.get_credit()
print(f"Balance via gRPC: {balance}")
