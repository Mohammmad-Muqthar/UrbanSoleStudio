from django.contrib import admin

# Register your models here.
from .models import CarouselImage
from .models import ProductImage

# Register your models here.
admin.site.register(CarouselImage)
admin.site.register(ProductImage)