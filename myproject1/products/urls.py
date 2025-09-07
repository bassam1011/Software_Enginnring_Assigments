from django.urls import path
from . import views

urlpatterns = [
    path("", views.products, name="products"),
     path('products/', views.all_products, name='all_products'),
]
