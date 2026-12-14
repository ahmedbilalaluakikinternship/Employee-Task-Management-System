
from django.contrib import admin
from django.urls import path, include
import debug_toolbar
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('employees/', include('employees.urls')),
    path('projects/', include('projects.urls')),
    path('tasks/', include('tasks.urls')),
    path('reports/', include('reports.urls')),
    path('__debug__/', include(debug_toolbar.urls)),

    # REST API URLs
    path('api/', include('employees.api_urls')),
    path('api/', include('projects.api_urls')),
]
