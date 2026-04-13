from django.urls import path
from .views import checkout, order_status,my_orders

urlpatterns = [
    path('checkout/', checkout, name='checkout'),
    path('status/<int:order_id>/', order_status, name='order_status'),

    path('my-orders/', my_orders, name='my_orders'),
]