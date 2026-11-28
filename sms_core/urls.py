
from django.contrib import admin
from django.urls import path, include

handler404 = 'students.views.custom_404'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
    path('academics/', include('academics.urls')),
    path('accounts/', include('accounts.urls')),
    path('api/', include('api.urls')),
]
