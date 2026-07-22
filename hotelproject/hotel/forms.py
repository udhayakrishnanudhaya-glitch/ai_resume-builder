from django import forms
from .models import Booking
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['customer_name', 'mobile', 'check_in', 'check_out']
    widgets = {
        'check_in': forms.DateInput(attrs={'type': 'date'},format='%Y-%m-%d'),
        'check_out': forms.DateInput(attrs={'type': 'date'},format='%Y-%m-%d'),
    }