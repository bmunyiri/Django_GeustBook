from django.db import models

# Create your models here.
from django.db import models

class GuestEntry(models.Model):
    # A short text field for the person's name
    name = models.CharField(max_length=100)
    
    # A longer text field for their message
    message = models.TextField()
    
    # A number field for the rating (e.g., 1 to 5)
    rating = models.IntegerField()
    
    # Automatically saves the exact date and time they submitted it
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        # This takes the first 30 characters of the message and adds '...'
        short_message = self.message[:30] + "..." if len(self.message) > 30 else self.message
        return f"{self.name} - {short_message} - {self.rating} stars"

