from django.shortcuts import render, redirect
from django.contrib import messages
from .models import PilotStudySignup

# Create your views here.

def home(request):
    """Home page view with hero section and product showcase"""
    return render(request, 'website/home.html')

def about(request):
    """About page with company information and mission"""
    return render(request, 'website/about.html')

def shop(request):
    """Shop page featuring the air quality sensor"""
    return render(request, 'website/shop.html')

def contact(request):
    """Contact page with pilot study signup form"""
    if request.method == 'POST':
        try:
            signup = PilotStudySignup(
                first_name=request.POST.get('first_name'),
                last_name=request.POST.get('last_name'),
                email=request.POST.get('email'),
                phone=request.POST.get('phone'),
                organization_name=request.POST.get('organization_name'),
                organization_type=request.POST.get('organization_type'),
                job_title=request.POST.get('job_title'),
                number_of_rooms=request.POST.get('number_of_rooms') or None,
                message=request.POST.get('message'),
            )
            signup.save()
            messages.success(request, 'Thank you for your interest! We will contact you soon about joining our pilot study.')
            return redirect('contact')
        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')

    return render(request, 'website/contact.html')
