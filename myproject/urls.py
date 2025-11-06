from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('poems/', include('poems.urls')),
    path('articles/', include('articles.urls')),
    path('news/', include('news.urls')),
]

