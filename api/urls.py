from django.urls import path
from .views import ProductAPiView,ProductDetailApiView

urlpatterns = [
    path('products/', ProductAPiView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailApiView.as_view(), name='product-detail'),
]
