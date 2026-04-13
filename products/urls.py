from django.urls import path
from django.urls import path
from .views import (
    
    ProductDetailView,CategoryView,ProductByCategoryView,ProductDeleteView,
    ProductImageUpdateView,ProductImageDeleteView
)
from .views import CategoryUpdateView,CategoryDeleteView,CategoryCreateView,ProductUpdateView
    
    

urlpatterns = [
    path('home/category', CategoryView, name='category_list'),

    path('category/<int:pk>/', ProductByCategoryView.as_view(), name='product_by_category'),
    


    path('category/add/', CategoryCreateView.as_view(), name='category_add'),
    path('category/edit/<int:pk>/', CategoryUpdateView.as_view(), name='category_edit'),
    path('category/delete/<int:pk>/', CategoryDeleteView.as_view(), name='category_delete'),

    path('product/edit/<int:pk>/', ProductUpdateView.as_view(), name='product_edit'),
    path('product/delete/<int:pk>/', ProductDeleteView.as_view(), name='product_delete'),

    path('products/productdetail/<int:pk>', ProductDetailView.as_view(), name='product_detail'),
    path('image/edit/<int:pk>/', ProductImageUpdateView.as_view(), name='image_edit'),
    path('image/delete/<int:pk>/', ProductImageDeleteView.as_view(), name='image_delete'),

]