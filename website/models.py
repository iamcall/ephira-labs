from django.db import models

# Create your models here.

class PilotStudySignup(models.Model):
    # Contact Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    # Organization Information
    organization_name = models.CharField(max_length=200)
    organization_type = models.CharField(max_length=100, choices=[
        ('hospital', 'Hospital'),
        ('nursing_home', 'Nursing Home'),
        ('assisted_living', 'Assisted Living Facility'),
        ('home_health', 'Home Health Agency'),
        ('other', 'Other'),
    ])
    job_title = models.CharField(max_length=100)

    # Additional Details
    number_of_rooms = models.IntegerField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.organization_name}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Pilot Study Signup'
        verbose_name_plural = 'Pilot Study Signups'
