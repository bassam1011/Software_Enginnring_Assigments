# emailer/urls.py
from django.urls import path
from .views import send_email

app_name = 'emailer'

urlpatterns = [
    path('send/', send_email, name='send_email'),
]