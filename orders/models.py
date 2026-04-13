from django.db import models
from django.contrib.auth.models import User
from products.models import Product



# 🧾 Order Model
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=15)

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(max_length=20, default="Pending") 

    def __str__(self):
        return f"Order {self.id}"


# 📦 Order Item Model
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')

    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    size = models.CharField(max_length=10)

    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return self.product.title