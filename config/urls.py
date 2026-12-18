
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('applications.urls')),
]
CSRF_COOKIE_NAME = 'applytrack_csrf'