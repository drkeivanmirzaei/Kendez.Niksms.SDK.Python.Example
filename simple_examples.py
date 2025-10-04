"""
Simple Examples for Kendez.NikSms Python SDK
This file contains simple examples for each SDK method
"""

# Import the actual SDK
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'Kendez.Niksms.SDK.Python'))

from niksms.rest import NiksmsRestClient
from niksms.grpc import NiksmsGrpcClient

# Configuration
API_KEY = "your_api_key_here"
SENDER_NUMBER = "10008663"
RECIPIENT_NUMBER = "09123456789"

def rest_examples():
    """Simple REST API examples"""
    print("=== REST API Examples ===")
    
    # Initialize REST client
    client = NiksmsRestClient(api_key=API_KEY)
    
    # 1. Send single SMS
    print("\n1. Send Single SMS:")
    result = client.send_single(
        sender_number=SENDER_NUMBER,
        phone=RECIPIENT_NUMBER,
        message="Hello from NikSms SDK!"
    )
    print(f"Result: {result}")
    
    # 2. Send group SMS
    print("\n2. Send Group SMS:")
    recipients = [
        {"phone": RECIPIENT_NUMBER, "message": "Group message 1"},
        {"phone": RECIPIENT_NUMBER, "message": "Group message 2"}
    ]
    result = client.send_group(
        sender_number=SENDER_NUMBER,
        message="Group message",
        recipients=recipients
    )
    print(f"Result: {result}")
    
    # 3. Send OTP
    print("\n3. Send OTP:")
    result = client.send_otp(
        sender_number=SENDER_NUMBER,
        phone=RECIPIENT_NUMBER,
        message="Your OTP code is: 123456"
    )
    print(f"Result: {result}")
    
    # 4. Get credit/balance
    print("\n4. Get Balance:")
    result = client.get_credit()
    print(f"Balance: {result}")
    
    # 5. Check SMS status
    print("\n5. Check SMS Status:")
    message_ids = ["12345", "67890"]  # Replace with actual message IDs
    result = client.get_sms_status(message_ids)
    print(f"Status: {result}")

def grpc_examples():
    """Simple gRPC examples"""
    print("\n=== gRPC Examples ===")
    
    # Initialize gRPC client
    client = NiksmsGrpcClient(api_key=API_KEY)
    
    # 1. Send single SMS via gRPC
    print("\n1. Send Single SMS (gRPC):")
    result = client.send_single(
        sender_number=SENDER_NUMBER,
        phone=RECIPIENT_NUMBER,
        message="Hello from NikSms gRPC!"
    )
    print(f"Result: {result}")
    
    # 2. Get credit via gRPC
    print("\n2. Get Balance (gRPC):")
    result = client.get_credit()
    print(f"Balance: {result}")

def main():
    """Run all examples"""
    print("Kendez.NikSms Python SDK - Simple Examples")
    print("=" * 50)
    
    # Run REST examples
    rest_examples()
    
    # Run gRPC examples
    grpc_examples()
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("\nNote: Replace 'your_api_key_here' with your actual API key")

if __name__ == "__main__":
    main()
