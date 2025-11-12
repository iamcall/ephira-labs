from django.contrib import admin
from .models import PilotStudySignup

# Register your models here.

@admin.register(PilotStudySignup)
class PilotStudySignupAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'organization_name', 'organization_type', 'created_at']
    list_filter = ['organization_type', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'organization_name']
    readonly_fields = ['created_at']
