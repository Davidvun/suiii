from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'event_type', 'ministry', 'start_datetime', 
                  'end_datetime', 'location', 'coordinator', 'assigned_volunteers', 
                  'max_volunteers', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'start_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'assigned_volunteers': forms.CheckboxSelectMultiple(),
        }
