# راهنمای سریع - NikSms Python SDK

## 📦 نصب

```bash
pip install niksms
```

## 🔑 دریافت API Key

1. به [webservice.niksms.com](https://webservice.niksms.com) بروید
2. ثبت‌نام کنید
3. API Key خود را از پنل کاربری دریافت کنید

## 🚀 نمونه‌های ساده

### 1. ارسال SMS ساده

```python
from niksms.rest import NiksmsRestClient

# ایجاد کلاینت
client = NiksmsRestClient(api_key="your_api_key")

# ارسال SMS
result = client.send_single(
    sender_number="10008663",
    phone="09123456789",
    message="سلام! این یک پیام تست است."
)

print(result)
```

### 2. ارسال SMS گروهی

```python
from niksms.rest import NiksmsRestClient

client = NiksmsRestClient(api_key="your_api_key")

# آماده‌سازی لیست گیرندگان
recipients = [
    {"phone": "09123456789", "message": "پیام 1"},
    {"phone": "09987654321", "message": "پیام 2"}
]

# ارسال گروهی
result = client.send_group(
    sender_number="10008663",
    message="پیام گروهی",
    recipients=recipients
)

print(result)
```

### 3. ارسال OTP

```python
from niksms.rest import NiksmsRestClient

client = NiksmsRestClient(api_key="your_api_key")

result = client.send_otp(
    sender_number="10008663",
    phone="09123456789",
    message="کد تایید شما: 123456"
)

print(result)
```

### 4. دریافت موجودی

```python
from niksms.rest import NiksmsRestClient

client = NiksmsRestClient(api_key="your_api_key")

balance = client.get_credit()
print(f"موجودی شما: {balance}")
```

### 5. بررسی وضعیت SMS

```python
from niksms.rest import NiksmsRestClient

client = NiksmsRestClient(api_key="your_api_key")

# بررسی وضعیت پیام‌ها
message_ids = ["12345", "67890"]
status = client.get_sms_status(message_ids)
print(status)
```

### 6. استفاده از gRPC

```python
from niksms.grpc import NiksmsGrpcClient

# کلاینت gRPC
client = NiksmsGrpcClient(api_key="your_api_key")

# ارسال SMS از طریق gRPC
result = client.send_single(
    sender_number="10008663",
    phone="09123456789",
    message="پیام از طریق gRPC"
)

print(result)
```

## 📁 فایل‌های نمونه

- `send_single_sms.py` - ارسال SMS ساده
- `send_group_sms.py` - ارسال SMS گروهی
- `send_otp.py` - ارسال OTP
- `get_balance.py` - دریافت موجودی
- `check_status.py` - بررسی وضعیت
- `grpc_example.py` - نمونه gRPC

## ⚠️ نکات مهم

1. **API Key را جایگزین کنید**: `"your_api_key"` را با API Key واقعی خود جایگزین کنید
2. **شماره فرستنده**: از شماره‌های معتبر استفاده کنید
3. **شماره گیرنده**: شماره موبایل گیرنده باید معتبر باشد
4. **پیام**: متن پیام را به فارسی یا انگلیسی بنویسید

## 🔧 مدیریت خطا

```python
try:
    result = client.send_single(
        sender_number="10008663",
        phone="09123456789",
        message="تست"
    )
    print("موفق:", result)
except Exception as e:
    print("خطا:", e)
```

## 📞 پشتیبانی

- وب‌سایت: [webservice.niksms.com](https://webservice.niksms.com)
- مستندات: [docs.webservice.niksms.com](https://docs.webservice.niksms.com)
