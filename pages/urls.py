from django.contrib import admin
from django.urls import path, include
from pages import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('catalog/', views.catalog, name='catalog'),
    path('returns/', views.returns, name='returns'),
    path('borrow/', views.borrow, name='borrow'),
]

