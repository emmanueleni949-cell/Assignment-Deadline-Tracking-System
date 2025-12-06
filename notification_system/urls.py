from django.urls import path
from . import views

urlpatterns = [
    path("set-reminder/<int:assignment_id>/", views.set_reminder, name="set_reminder"),
]
