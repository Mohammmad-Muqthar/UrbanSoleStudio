from django.db import models

# This module models the schema

# Every model listed here, when we run the migration commands,
# Will either create, or alter related tables


# Create your models here.
class CarouselImage(models.Model):
    image = models.ImageField(upload_to='carousel/')
    title = models.CharField(max_length=200)
    caption = models.TextField(max_length=300)
    added_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    def _str_(self):
        return f"Carousel - {self.title.capitalize()}"


