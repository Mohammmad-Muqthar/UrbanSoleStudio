from django.shortcuts import render,redirect
from django.views.generic import (
    ListView,DetailView,CreateView,
)
from .models import(
    Product,ProductImage,Category
) 

from .forms import ProductImageForm
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy


#only to render homepagecategory
def CategoryView(request):
    template = 'products/category.html'
    context = {
        # This will be an array of all active carousel image objects mapped from DB
        'category_images' : Category.objects.all(),
        'show_header': True 
    }

    return render(
        request = request,
        template_name= template,
        context= context
    )



















#category based view
class CategoryUpdateView(UpdateView):
    model = Category
    fields = ['title', 'image']
    template_name = 'products/includes/category_edit.html'
    success_url = reverse_lazy('home_page')  # change if needed


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'products/includes/category_delete.html'
    success_url = reverse_lazy('home_page')


class CategoryCreateView(CreateView):
    model = Category
    fields = ['title', 'image']
    template_name = 'products/includes/addcategory.html'
    success_url = reverse_lazy('home_page')  # change if needed




from django.views.generic.edit import FormMixin
from django.urls import reverse_lazy
from .forms import ProductForm


class ProductByCategoryView(ListView):
    template_name = 'products/product_list.html'
    model = Product
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.filter(category_id=self.kwargs['pk'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = ProductForm()
        context['category'] = Category.objects.get(pk=self.kwargs['pk'])
        return context

    def post(self, request, *args, **kwargs):
        form = ProductForm(request.POST, request.FILES)
        category = Category.objects.get(pk=self.kwargs['pk'])

        if form.is_valid():
            product = form.save(commit=False)
            product.category = category
            product.save()
            form.save_m2m()
            return redirect('product_by_category', pk=category.pk)

        # IMPORTANT: set object_list manually
        self.object_list = self.get_queryset()

        context = self.get_context_data()
        context['form'] = form
        context['category'] = category

        return self.render_to_response(context)

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/includes/edit_product.html'

    def get_success_url(self):
        return reverse_lazy('product_by_category', kwargs={'pk': self.object.category.pk})


class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'products/includes/delete_product.html'

    def get_success_url(self):
        return reverse_lazy('product_by_category', kwargs={'pk': self.object.category.pk})

    # 🔒 only admin can delete
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            return redirect('category_list')  # or home
        return super().dispatch(request, *args, **kwargs)



#productdetail

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/productdetail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = ProductImageForm()   # 👈 add form
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = ProductImageForm(request.POST, request.FILES)

        if form.is_valid():
            image = form.save(commit=False)
            image.product = self.object   # 🔥 auto assign product
            image.save()

            return redirect('product_detail', pk=self.object.pk)

        context = self.get_context_data()
        context['form'] = form
        return self.render_to_response(context)

# EDIT IMAGE
class ProductImageUpdateView(UpdateView):
    model = ProductImage
    fields = ['image', 'caption']
    template_name = 'products/includes/updateimage.html'

    def get_success_url(self):
        return reverse_lazy('product_detail', kwargs={'pk': self.object.product.pk})


# DELETE IMAGE
class ProductImageDeleteView(DeleteView):
    model = ProductImage
    template_name = 'products/includes/deleteimage.html'

    def get_success_url(self):
        return reverse_lazy('product_detail', kwargs={'pk': self.object.product.pk})