from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.http import JsonResponse
from django.db.models import Avg
from datetime import date, timedelta, datetime
from .models import City, Mall, Store, TimeSlot, Booking, Review, MallReview
from .ai_bot import ask_bot
import razorpay

def home(request):
    cities = City.objects.all()
    selected_city_id = request.GET.get('city')
    if selected_city_id:
        malls = Mall.objects.filter(city_id=selected_city_id)
        selected_city = City.objects.get(id=selected_city_id)
    else:
        malls = Mall.objects.all()
        selected_city = None
    top_stores = Store.objects.filter(is_bookable=True).select_related(
        'floor__mall__city'
    )[:8]
    return render(request, 'mall/home.html', {
        'cities': cities,
        'malls': malls,
        'selected_city': selected_city,
        'top_stores': top_stores,
    })

def mall_list(request, city_id):
    city = get_object_or_404(City, id=city_id)
    malls = Mall.objects.filter(city=city)
    return render(request, 'mall/mall_list.html', {'city': city, 'malls': malls})

def mall_detail(request, mall_id):
    mall = get_object_or_404(Mall, id=mall_id)
    floors = mall.floors.prefetch_related('stores').all()
    mall_reviews = MallReview.objects.filter(mall=mall).select_related('user').order_by('-created_at')
    avg_rating = mall_reviews.aggregate(Avg('rating'))['rating__avg']
    user_reviewed = False
    if request.user.is_authenticated:
        user_reviewed = MallReview.objects.filter(mall=mall, user=request.user).exists()
    return render(request, 'mall/mall_detail.html', {
        'mall': mall,
        'floors': floors,
        'mall_reviews': mall_reviews,
        'avg_rating': avg_rating,
        'user_reviewed': user_reviewed,
    })

@login_required
def add_mall_review(request, mall_id):
    mall = get_object_or_404(Mall, id=mall_id)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '')
        if MallReview.objects.filter(mall=mall, user=request.user).exists():
            messages.error(request, 'You have already reviewed this mall.')
            return redirect('mall_detail', mall_id=mall.id)
        if not rating or int(rating) not in range(1, 6):
            messages.error(request, 'Please select a valid rating.')
            return redirect('mall_detail', mall_id=mall.id)
        MallReview.objects.create(
            mall=mall,
            user=request.user,
            rating=int(rating),
            comment=comment,
        )
        messages.success(request, 'Mall review submitted!')
    return redirect('mall_detail', mall_id=mall.id)

def store_detail(request, store_id):
    store = get_object_or_404(Store, id=store_id)
    today = date.today()
    days = [today + timedelta(days=i) for i in range(7)]
    selected_date_str = request.GET.get('date', str(today))
    try:
        selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
    except:
        selected_date = today
    slots = TimeSlot.objects.filter(store=store, date=selected_date).order_by('start_time')
    reviews = Review.objects.filter(store=store).select_related('user').order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']
    user_reviewed = False
    if request.user.is_authenticated:
        user_reviewed = Review.objects.filter(store=store, user=request.user).exists()
    return render(request, 'mall/store_detail.html', {
        'store': store,
        'days': days,
        'selected_date': selected_date,
        'slots': slots,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'user_reviewed': user_reviewed,
    })

@login_required
def add_review(request, store_id):
    store = get_object_or_404(Store, id=store_id)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '')
        if Review.objects.filter(store=store, user=request.user).exists():
            messages.error(request, 'You have already reviewed this store.')
            return redirect('store_detail', store_id=store.id)
        if not rating or int(rating) not in range(1, 6):
            messages.error(request, 'Please select a valid rating.')
            return redirect('store_detail', store_id=store.id)
        Review.objects.create(
            store=store,
            user=request.user,
            rating=int(rating),
            comment=comment,
        )
        messages.success(request, 'Review submitted successfully!')
    return redirect('store_detail', store_id=store.id)

@login_required
def booking_confirm(request, slot_id):
    slot = get_object_or_404(TimeSlot, id=slot_id)
    if not slot.is_available():
        messages.error(request, 'Sorry, this slot is fully booked!')
        return redirect('store_detail', store_id=slot.store.id)
    amount = 0
    if slot.store.category == 'cinema':
        amount = 25000
    elif slot.store.category == 'salon':
        amount = 50000
    elif slot.store.category == 'restaurant':
        amount = 80000
    elif slot.store.category == 'gaming':
        amount = 30000
    else:
        amount = 10000
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    order = client.order.create({
        'amount': amount,
        'currency': 'INR',
        'payment_capture': 1,
    })
    return render(request, 'mall/booking_confirm.html', {
        'slot': slot,
        'amount': amount // 100,
        'razorpay_order_id': order['id'],
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
    })

@login_required
def booking_success(request):
    if request.method == 'POST':
        slot_id = request.POST.get('slot_id')
        payment_id = request.POST.get('razorpay_payment_id')
        if Booking.objects.filter(payment_id=payment_id).exists():
            messages.error(request, 'This payment has already been processed.')
            return redirect('my_bookings')
        slot = get_object_or_404(TimeSlot, id=slot_id)
        booking = Booking.objects.create(
            user=request.user,
            slot=slot,
            status='confirmed',
            payment_id=payment_id,
        )
        slot.booked_seats += 1
        slot.save()
        return render(request, 'mall/booking_success.html', {'booking': booking})
    return redirect('home')

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(
        user=request.user
    ).select_related('slot__store__floor__mall').order_by('-booked_at')
    return render(request, 'mall/my_bookings.html', {'bookings': bookings})

def ai_chat(request):
    mall_id = request.GET.get('mall_id')
    mall = None
    if mall_id:
        try:
            mall = Mall.objects.get(id=mall_id)
        except Mall.DoesNotExist:
            pass
    if request.method == 'POST':
        question = request.POST.get('question', '').strip()
        if question:
            try:
                answer = ask_bot(question, mall)
            except Exception as e:
                print(f"BOT ERROR: {e}")
                answer = "Sorry, I'm having trouble right now. Please try again!"
            return JsonResponse({'answer': answer})
        return JsonResponse({'answer': 'Please type a question!'})
    return JsonResponse({'answer': 'Ready!'})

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