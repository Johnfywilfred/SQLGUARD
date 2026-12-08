from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import datetime, timedelta
from . import models
# FILE UPLOAD AND VIEW
from  django.core.files.storage import FileSystemStorage
# SESSION
from django.conf import settings
from .models import *
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from ML.sql_injection import predict

def first(request):
    return render(request,'index.html')
def index(request):
    return render(request,'index.html')
def addreg(request):
    if request.method=="POST":
        a = request.POST.get('first_name')
        b = request.POST.get('last_name')
        c = request.POST.get('phone')
        d = request.POST.get('email')
        e = request.POST.get('password')
        
        # Check for SQL injection
        if any(predict(v) == "sql_injection" for v in [a, b, c, d, e]):
            incident = SqlInjectionIncident(
                email_attempted=d,
                password_attempted=e,
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                is_sql_injection=True
            )
            incident.save()
            return render(request, 'register.html', {'message':'Suspicious input detected'})
        if user_tb.objects.filter(email=d).exists():
            print("Email already exists")
            return render(request, 'register.html', {'message':'Email already exists'})
        else:
            user_tb(first_name=a, last_name=b, phone=c, email=d, password=e).save()
            return render(request,'login.html',{'message':'Registration successful.'})
    return redirect(login)

def register(request):
    return render(request,'register.html')

def login(request):
    return render(request,'login.html')

def addlogin(request):
    email = request.POST.get('email')
    password = request.POST.get('password')

    print("Email:", email, "Password:", password)
    
    # Check for SQL injection in email and password
    email_sql = predict(email) == "sql_injection"
    password_sql = predict(password) == "sql_injection"
    
    if email_sql or password_sql:
        # Save incident
        incident = SqlInjectionIncident(
            email_attempted=email,
            password_attempted=password,
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            is_sql_injection=True
        )
        incident.save()
        return render(request, 'login.html', {'message':'Suspicious input detected'})
    
    
    
    if email == 'user@gmail.com' and password =='123':
        request.session['admin'] = 'admin'
        return render(request,'index.html')

    elif user_tb.objects.filter(email=email, password=password).exists():
            userdetails = user_tb.objects.get(email=request.POST['email'], password=password)
            request.session['uid'] = userdetails.id
            return render(request,'index.html')

    else:
        return render(request, 'login.html', {'message':'Invalid Email or Password'})
    



def v_users(request):
    if not request.session.get('admin'):
        return redirect(login)
    user = user_tb.objects.all()
    return render(request,'viewusers.html',{'result':user})

def v_incidents(request):
    if not request.session.get('admin'):
        return redirect(login)
    incidents = SqlInjectionIncident.objects.all().order_by('-detected_at')
    return render(request,'viewincidents.html',{'incidents':incidents})

def profile(request):
    uid = request.session.get('uid')
    if not uid:
        return redirect(login)
    try:
        user = user_tb.objects.get(id=uid)
    except user_tb.DoesNotExist:
        return redirect(login)
    return render(request, 'profile.html', {'user': user})

def v_feedbacks(request):
    if not request.session.get('admin'):
        return redirect(login)
    feedbacks = Feedback.objects.select_related('user').order_by('-submitted_at')
    return render(request, 'viewfeedbacks.html', {'feedbacks': feedbacks})

def feedback(request):
    uid = request.session.get('uid')
    if not uid:
        return redirect(login)
    try:
        user = user_tb.objects.get(id=uid)
    except user_tb.DoesNotExist:
        return redirect(login)

    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        rating = request.POST.get('rating', 5)
        if message:
            Feedback.objects.create(user=user, message=message, rating=rating)
            return render(request, 'feedback.html', {'user': user, 'success': True})
        return render(request, 'feedback.html', {'user': user, 'error': 'Please enter a message.'})

    return render(request, 'feedback.html', {'user': user})

def logout(request):
    session_keys=list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(first)
