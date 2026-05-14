from django.urls import path
from .views import (
    ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView,
    SellerListView, SellerCreateView, SellerUpdateView, SellerDeleteView,
    BuyerListView, BuyerCreateView, BuyerUpdateView, BuyerDeleteView,
    SaleListView, SaleCreateView, SaleUpdateView, SaleDeleteView,
    ReportView
)

urlpatterns = [
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/add/', ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/edit/', ProductUpdateView.as_view(), name='product_edit'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),

    path('sellers/', SellerListView.as_view(), name='seller_list'),
    path('sellers/add/', SellerCreateView.as_view(), name='seller_create'),
    path('sellers/<int:pk>/edit/', SellerUpdateView.as_view(), name='seller_edit'),
    path('sellers/<int:pk>/delete/', SellerDeleteView.as_view(), name='seller_delete'),

    path('buyers/', BuyerListView.as_view(), name='buyer_list'),
    path('buyers/add/', BuyerCreateView.as_view(), name='buyer_create'),
    path('buyers/<int:pk>/edit/', BuyerUpdateView.as_view(), name='buyer_edit'),
    path('buyers/<int:pk>/delete/', BuyerDeleteView.as_view(), name='buyer_delete'),

    path('sales/', SaleListView.as_view(), name='sale_list'),
    path('sales/add/', SaleCreateView.as_view(), name='sale_create'),
    path('sales/<int:pk>/edit/', SaleUpdateView.as_view(), name='sale_edit'),
    path('sales/<int:pk>/delete/', SaleDeleteView.as_view(), name='sale_delete'),

    path('reports/', ReportView.as_view(), name='reports'),
]