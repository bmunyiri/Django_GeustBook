from django import forms
from .models import GuestEntry

class GuestEntryForm(forms.ModelForm):
    class Meta:
        model = GuestEntry
        fields = ['name', 'message', 'rating']
        labels = {
            'name': 'Your Name',    
            'message': 'Your Message',
            'rating': 'Your Rating(1-5)',
        }
