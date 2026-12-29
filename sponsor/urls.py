from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path
from . import views
urlpatterns = [path("",views.home,name="home"),path("setup/",views.setup,name="setup"),path("login/",auth.LoginView.as_view(template_name="login.html"),name="login"),path("logout/",auth.LogoutView.as_view(),name="logout"),path("admin/",admin.site.urls)]
