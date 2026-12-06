from django.contrib import admin
from django.urls import path
from django.views.static import serve
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', serve, {
        'document_root': settings.BASE_DIR / 'static',
        'path': 'timetable.html'
    }),
]