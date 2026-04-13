from django.urls import path
from .views import initiate_payment,cod_success,payment_success

urlpatterns = [
    path('pay/<int:order_id>/', initiate_payment, name='initiate_payment'),

     path('success/<int:order_id>/', payment_success, name='payment_success'),

    path('cod/<int:order_id>/', cod_success, name='cod_success'),
]