from django.urls import path 
from .views import (
     homeView, aboutView

)




from .import views  
  
urlpatterns = [
    path('', homeView, name = 'home_page'),
    path('about/', aboutView, name = 'about_page'),



    path('carousels/', views.CarouselImageList.as_view(), name ='carousel_list'),
    path('carousels/add', views.CreateImageView.as_view(), name ='add_carousel'),
    path('carousels/del/<int:pk>', views.DeleteImageView.as_view(), name ='del_carousel'),
    path('carousels/edit/<int:pk>', views.UpdateImageView.as_view(), name ='edit_carousel'),
]