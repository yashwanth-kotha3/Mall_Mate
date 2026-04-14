import os
import django
from datetime import date, timedelta, time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from mall.models import Store, TimeSlot

# Clear existing slots
TimeSlot.objects.all().delete()
print("Cleared old slots...")

# Slot configs per category
SLOT_CONFIG = {
    'cinema': [
        (time(10, 0), time(13, 0)),
        (time(13, 30), time(16, 30)),
        (time(17, 0), time(20, 0)),
        (time(20, 30), time(23, 30)),
    ],
    'salon': [
        (time(9, 0),  time(9, 45)),
        (time(10, 0), time(10, 45)),
        (time(11, 0), time(11, 45)),
        (time(12, 0), time(12, 45)),
        (time(14, 0), time(14, 45)),
        (time(15, 0), time(15, 45)),
        (time(16, 0), time(16, 45)),
        (time(17, 0), time(17, 45)),
    ],
    'restaurant': [
        (time(12, 0), time(13, 0)),
        (time(13, 0), time(14, 0)),
        (time(19, 0), time(20, 0)),
        (time(20, 0), time(21, 0)),
        (time(21, 0), time(22, 0)),
    ],
    'gaming': [
        (time(10, 0), time(11, 0)),
        (time(11, 0), time(12, 0)),
        (time(14, 0), time(15, 0)),
        (time(15, 0), time(16, 0)),
        (time(17, 0), time(18, 0)),
        (time(18, 0), time(19, 0)),
        (time(20, 0), time(21, 0)),
    ],
}

SEATS_CONFIG = {
    'cinema': 50,
    'salon': 3,
    'restaurant': 20,
    'gaming': 15,
}

# Generate for next 7 days
today = date.today()
days = [today + timedelta(days=i) for i in range(7)]

bookable_stores = Store.objects.filter(is_bookable=True)
total = 0

for store in bookable_stores:
    slots = SLOT_CONFIG.get(store.category, [])
    seats = SEATS_CONFIG.get(store.category, 10)
    for day in days:
        for start, end in slots:
            TimeSlot.objects.create(
                store=store,
                date=day,
                start_time=start,
                end_time=end,
                total_seats=seats,
                booked_seats=0,
            )
            total += 1

print(f"✅ Generated {total} slots for {bookable_stores.count()} bookable stores!")
print(f"   Covers next 7 days from {today}")