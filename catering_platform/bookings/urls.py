from django.urls import path
from . import views 
from .views import (
    booking_step1,
    booking_step2,
    booking_step3,
    booking_summary,
    check_date
)

urlpatterns = [
    path("step1/", booking_step1, name="booking_step1"),
    path("step2/", booking_step2, name="booking_step2"),
    path("step3/", booking_step3, name="booking_step3"),
    path("summary/", booking_summary, name="booking_summary"),
    path("check-date/", check_date, name="check_date"),
    path('chat/<int:booking_id>/', views.chat_view, name='chat'),
    # bookings/urls.py
    path('timeline/download/<int:booking_id>/', views.download_timeline, name='download_timeline')
]