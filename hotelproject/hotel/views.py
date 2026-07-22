from django.shortcuts import render
from .models import Room
from django.shortcuts import render, get_object_or_404, redirect
from .forms import BookingForm
from .models import Booking, Room
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Room, Booking
def dashboard(request):
    total_users = User.objects.count()
    total_rooms = Room.objects.count()
    total_bookings = Booking.objects.count()
    available_rooms = Room.objects.filter(is_available=True).count()
    booked_rooms = Room.objects.filter(is_available=False).count()
    context = {
        "total_users": total_users,
        "total_rooms": total_rooms,
        "total_bookings": total_bookings,
        "available_rooms": available_rooms,
        "booked_rooms": booked_rooms,
    }
    return render(request, "dashboard.html", context)
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})
def booking_history(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, "booking_history.html", {"bookings": bookings})
def cancel_booking(request, id):
    booking = get_object_or_404(Booking, id=id)
    booking.room.is_available = True
    booking.room.save()
    booking.delete()
    return redirect("booking_history")
def home(request):
    query = request.GET.get("q")
    if query:
        rooms = Room.objects.filter(room_type__icontains=query)
    else:
        rooms = Room.objects.all()
    return render(request, "index.html", {"rooms": rooms})
from django.contrib.auth.decorators import login_required
@login_required
def book_room(request, id):
    room = get_object_or_404(Room, id=id)
    if request.method == "POST":
        print("POST request received")
        form = BookingForm(request.POST)
        print("Is Valid:", form.is_valid())
        print(form.errors)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.room = room
            booking.user = request.user
            booking.save()
            room.is_available = False
            room.save()
            return render(request, "success.html")
    else:
        form = BookingForm()
    return render(request, "booking.html", {
        "form": form,
        "room": room
    })
