from django.db import models
from django.contrib.auth.models import User
class Room(models.Model):
    room_number = models.CharField(max_length=10)
    room_type = models.CharField(max_length=50)
    price = models.IntegerField()
    is_available = models.BooleanField(default=True)
    photo = models.ImageField(upload_to="rooms/", blank=True, null=True)
    photo2 = models.ImageField(upload_to="rooms/", blank=True, null=True)
    photo3 = models.ImageField(upload_to="rooms/", blank=True, null=True)
    photo4 = models.ImageField(upload_to="rooms/", blank=True, null=True)
    rating = models.FloatField(default=4.5)
    ac = models.BooleanField(default=True)
    tv = models.BooleanField(default=True)
    wifi = models.BooleanField(default=True)
    def __str__(self):
        return self.room_number
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    check_in = models.DateField()
    check_out = models.DateField()
    def __str__(self):
        return self.customer_name

    
    
