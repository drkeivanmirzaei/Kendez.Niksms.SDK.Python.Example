# Kendez.NikSms Python SDK - Simple Examples

نمونه‌های ساده برای استفاده از SDK پایتون NikSms

## نصب SDK

```bash
pip install niksms
```

## تنظیمات

قبل از اجرای نمونه‌ها، API Key خود را در فایل‌ها قرار دهید:

```python
API_KEY = "your_actual_api_key_here"
```

## نمونه‌های ساده

### 1. ارسال SMS ساده
```bash
python send_single_sms.py
```

### 2. ارسال SMS گروهی
```bash
python send_group_sms.py
```

### 3. ارسال OTP
```bash
python send_otp.py
```

### 4. دریافت موجودی
```bash
python get_balance.py
```

### 5. بررسی وضعیت SMS
```bash
python check_status.py
```

### 6. استفاده از gRPC
```bash
python grpc_example.py
```

### 7. همه نمونه‌ها
```bash
python simple_examples.py
```

## کد ساده

```python
from niksms.rest import NiksmsRestClient

# ایجاد کلاینت
client = NiksmsRestClient(api_key="your_api_key")

# ارسال SMS
result = client.send_single(
    sender_number="10008663",
    phone="09123456789",
    message="سلام!"
)

print(result)
```

## دریافت API Key

1. به [webservice.niksms.com](https://webservice.niksms.com) بروید
2. ثبت‌نام کنید
3. API Key خود را دریافت کنید
