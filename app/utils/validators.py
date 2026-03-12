import uuid
import re

def validate_amount(amount):
    if not isinstance(amount, int) or isinstance(amount, bool):
        return False
    return amount >= 1

def validate_currency(currency):
    return isinstance(currency, str) and len(currency) == 3

def validate_email(email):
    if not isinstance(email, str): return False
    return "@" in email and "." in email

def generate_id(prefix):
    return f"{prefix}_{uuid.uuid4().hex[:8]}"