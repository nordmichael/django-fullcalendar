from django.urls import path
from django.contrib import admin
from demo import views

urlpatterns = [
    path('', views.index, name='index'),
    path('all_events/', views.all_events, name='all_events'),
    path('admin/', admin.site.urls),
]
