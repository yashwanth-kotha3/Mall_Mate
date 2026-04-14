from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('city/<int:city_id>/', views.mall_list, name='mall_list'),
    path('mall/<int:mall_id>/', views.mall_detail, name='mall_detail'),
    path('mall/<int:mall_id>/map/', views.floor_map, name='floor_map'),
    path('mall/<int:mall_id>/review/', views.add_mall_review, name='add_mall_review'),
    path('store/<int:store_id>/', views.store_detail, name='store_detail'),
    path('store/<int:store_id>/review/', views.add_review, name='add_review'),
    path('book/<int:slot_id>/', views.booking_confirm, name='booking_confirm'),
    path('booking/success/', views.booking_success, name='booking_success'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('ai-chat/', views.ai_chat, name='ai_chat'),
]