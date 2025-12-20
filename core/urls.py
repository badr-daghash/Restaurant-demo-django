from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurant_list, name='restaurant_list'),
    path('restaurant/<int:id>/', views.restaurant_details, name='restaurant_detail'),
    path('reserve/<int:table_id>/', views.reservation_create, name='reservation_create'),
    path('restaurant/create/', views.restaurant_create, name='restaurant_create'),
    
]