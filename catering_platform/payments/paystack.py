import requests
from django.conf import settings

def initialize_payment(email, amount, reference):
    url = "https://api.paystack.co/transaction/initialize"

    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "email": email,
        "amount": int(amount * 100),  # kobo
        "reference": reference,
    }

    response = requests.post(url, json=data, headers=headers)
    return response.json()
