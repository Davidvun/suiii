from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'ministry', 'start_datetime', 'location', 'volunteer_count', 'is_active']
    list_filter = ['event_type', 'is_active', 'start_datetime', 'ministry']
    search_fields = ['title', 'description', 'location']
    filter_horizontal = ['assigned_volunteers']
