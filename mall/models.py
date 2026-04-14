from django.db import models
from django.contrib.auth.models import User

class City(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Mall(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='malls')
    name = models.CharField(max_length=200)
    address = models.TextField()
    image_url = models.URLField(blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Floor(models.Model):
    mall = models.ForeignKey(Mall, on_delete=models.CASCADE, related_name='floors')
    number = models.IntegerField()
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.mall.name} - {self.name}"

class Store(models.Model):
    CATEGORY_CHOICES = [
        ('cinema', 'Cinema'),
        ('salon', 'Salon & Spa'),
        ('restaurant', 'Restaurant'),
        ('gaming', 'Gaming Zone'),
        ('grocery', 'Grocery'),
        ('fashion', 'Fashion'),
        ('other', 'Other'),
    ]
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE, related_name='stores')
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True, null=True)
    is_bookable = models.BooleanField(default=False)
    open_time = models.TimeField()
    close_time = models.TimeField()

    def __str__(self):
        return self.name

class TimeSlot(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='slots')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    total_seats = models.IntegerField(default=10)
    booked_seats = models.IntegerField(default=0)

    def is_available(self):
        return self.booked_seats < self.total_seats

    def __str__(self):
        return f"{self.store.name} | {self.date} | {self.start_time}"

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, related_name='bookings')
    booked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_id = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.slot.store.name}"

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} → {self.store.name} ({self.rating}★)"

class MallReview(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mall = models.ForeignKey(Mall, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} → {self.mall.name} ({self.rating}★)"
def floor_map(request, mall_id):
    mall = get_object_or_404(Mall, id=mall_id)
    floors = mall.floors.prefetch_related('stores').all()
    selected_floor_id = request.GET.get('floor')
    selected_floor = None

    if selected_floor_id:
        try:
            selected_floor = floors.get(id=selected_floor_id)
        except:
            selected_floor = floors.first()
    else:
        selected_floor = floors.first()

    return render(request, 'mall/floor_map.html', {
        'mall': mall,
        'floors': floors,
        'selected_floor': selected_floor,
    })