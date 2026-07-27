from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("book/<int:id>/", views.book_room, name="book_room"),
    path("bookings/", views.booking_history, name="booking_history"),
    path("register/", views.register, name="register"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("cancel/<int:id>/", views.cancel_booking, name="cancel_booking"),
    path("room/<int:id>/", views.room_detail, name="room_detail"),
    path("invoice/<int:booking_id>/", views.download_invoice, name="download_invoice"),
]