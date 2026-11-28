
from django.contrib import admin
from .models import GuestEntry

@admin.register(GuestEntry)
class GuestEntryAdmin(admin.ModelAdmin):
    # This creates nice columns in the admin list view
    list_display = ('name', 'rating', 'created_at')
