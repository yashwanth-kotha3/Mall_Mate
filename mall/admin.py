from django.contrib import admin
from .models import City, Mall, Floor, Store, TimeSlot, Booking, Review, MallReview

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Mall)
class MallAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'address']

@admin.register(Floor)
class FloorAdmin(admin.ModelAdmin):
    list_display = ['name', 'number', 'mall']

@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'floor', 'is_bookable', 'open_time', 'close_time']
    list_filter = ['category', 'is_bookable']

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['store', 'date', 'start_time', 'end_time', 'total_seats', 'booked_seats']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user', 'slot', 'status', 'booked_at']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'store', 'rating', 'created_at']

@admin.register(MallReview)
class MallReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'mall', 'rating', 'created_at']