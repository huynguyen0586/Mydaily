# tracker/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Home page route
    path('calendar/', views.calendar_view, name='calendar'),  # Calendar page route without date parameters
    path('signup/', views.signup_view, name='signup'),  # User registration page route
    path('login/', views.login_view, name='login'),  # User login page route
    path('logout/', views.logout_view, name='logout'),  # User logout action route
    path('calendar/<int:year>/<int:month>/', views.calendar_view, name='calendar_view'),  
    # Calendar page route with year and month parameters for specific month view
]
