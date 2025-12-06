from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Users.urls')), 
    path('', include('Assignment.urls')),
    path('', include('notification_system.urls')),
]
