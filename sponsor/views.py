from django.contrib.auth import login
from django.conf import settings
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db import transaction, OperationalError
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Installation

def home(request):
    if not Installation.objects.filter(pk=1,claimed=True).exists() and not User.objects.exists():
        return redirect("setup")
    if not request.user.is_authenticated:
        return redirect("login")
    return render(request,"home.html",{"installation":Installation.objects.filter(pk=1).first()})

def setup(request):
    if User.objects.exists() or Installation.objects.filter(pk=1,claimed=True).exists():
        return redirect("login")
    if not settings.TRUSTED_SETUP:
        return HttpResponse("Initial setup requires private installation access.", status=403)
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                Installation.objects.get_or_create(pk=1)
                if not Installation.objects.filter(pk=1,claimed=False).update(claimed=True):
                    return redirect("login")
                if User.objects.exists():
                    return redirect("login")
                user = form.save(commit=False)
                user.is_staff = user.is_superuser = True
                user.save()
        except OperationalError:
            return HttpResponse("Setup busy; retry.",status=409)
        login(request,user)
        return redirect("home")
    return render(request,"setup.html",{"form":form})
