from datetime import datetime, timedelta
import random

def random_past_date(days_back: int):
    return datetime.now() - timedelta(days=random.randint(1, days_back))

def random_future_date(days_forward: int):
    return datetime.now() + timedelta(days=random.randint(1, days_forward))
