from django import forms 
from .models import Category, Product, ProductImage


# ---------------- CATEGORY FORM ----------------
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['title', 'image']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Category Title'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            })
        }







# ---------------- PRODUCT FORM ----------------
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product 

        # 🔥 IMPORTANT: added category + sizes
        fields = ['title', 'desc', 'thumbnail', 'price', 'stock', 'sizes']

        widgets = {
            # CATEGORY DROPDOWN
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Product Title'
            }),

            'desc': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description',
                'rows': 4
            }),

            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Price'
            }),

            'stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Stock'
            }),

            'thumbnail': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            # 🔥 SIZES (MULTI SELECT)
            'sizes': forms.CheckboxSelectMultiple()
        }


# ---------------- PRODUCT IMAGE FORM ----------------
class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage 
        fields = ['image', 'caption']

        widgets = {
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
            'caption': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Image Caption',
            })
        }