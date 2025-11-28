from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('gatepass/', include('gatepass.urls')),  # this connects your app
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('gatepass.urls')),# for login/logout
]
