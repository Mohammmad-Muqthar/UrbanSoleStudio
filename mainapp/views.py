from django.shortcuts import render
from django.urls import reverse_lazy
from .models import CarouselImage
from products.models import Category


# Views.py handles request-response
# It also handles the DML and DQL operations required for the same.

# Create your views here.

def homeView(request):
    template = 'mainapp/home.html'
    context = {
        # This will be an array of all active carousel image objects mapped from DB
        'carousel_images' : CarouselImage.objects.filter(is_active = False),
        'category_images' : Category.objects.all()
    }

    return render(
        request = request,
        template_name= template,
        context= context
    )

def aboutView(request):
    template = 'mainapp/about.html'

    context = {
    }

    return render(
        request=request,
        template_name=template,
        context=context
    )





from django.views.generic import (
        ListView,CreateView,DeleteView,UpdateView

)
class CarouselImageList(ListView):
    template_name = 'mainapp/carousel/carousel_list.html'
    model = CarouselImage
    context_object_name = 'carousel_images'

class CreateImageView(CreateView):
    template_name = 'mainapp/carousel/add_carousel.html'
    model = CarouselImage
    fields ='__all__'
    success_url = reverse_lazy('carousel_list')


class DeleteImageView(DeleteView):
    template_name = 'mainapp/carousel/del_carousel.html'
    model = CarouselImage
    fields ='__all__'
    success_url = reverse_lazy('carousel_list')
    

 
class UpdateImageView(UpdateView):
    template_name = 'mainapp/carousel/edit_carousel.html'
    model = CarouselImage
    fields ='__all__'
    success_url = reverse_lazy('carousel_list')









