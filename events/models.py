from django.db import models
from django.conf import settings

class Event(models.Model):
    EVENT_TYPE_CHOICES = (
        ('mass', 'Mass'),
        ('meeting', 'Meeting'),
        ('outreach', 'Outreach Program'),
        ('fundraiser', 'Fundraiser'),
        ('celebration', 'Celebration'),
        ('other', 'Other'),
    )
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    event_type = models.CharField(max_length=20, choices=EVENT_TYPE_CHOICES, default='other')
    ministry = models.ForeignKey('ministries.Ministry', on_delete=models.SET_NULL, null=True, blank=True, related_name='events')
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    location = models.CharField(max_length=300)
    coordinator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='coordinated_events')
    assigned_volunteers = models.ManyToManyField('volunteers.Volunteer', related_name='assigned_events', blank=True)
    max_volunteers = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-start_datetime']
    
    def __str__(self):
        return f"{self.title} - {self.start_datetime.date()}"
    
    def volunteer_count(self):
        return self.assigned_volunteers.count()
