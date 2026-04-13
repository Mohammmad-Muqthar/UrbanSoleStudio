from django import forms

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from django.contrib.auth.models import User


GENERAL_STYLE_ATTRS = {
    'class' : 'form-control'
    }

class UserRegistrationForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs=GENERAL_STYLE_ATTRS))
    email = forms.EmailField(widget=forms.EmailInput(attrs=GENERAL_STYLE_ATTRS))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs=GENERAL_STYLE_ATTRS))
    password2= forms.CharField(widget=forms.PasswordInput(attrs=GENERAL_STYLE_ATTRS))


    class Meta:
        model = User
        fields = [
            'username', 'email', 'password1', 'password2'   
        ]  

    #validation function for 'email' attribute
    def clean_email(self):
        #fetch the email from signup form
        submitted_email = self.cleaned_data.get('email')

        #checking if the form submitted email already belongs to a registred user
        if User.objects.filter(email = submitted_email).exists():
            raise forms.validationError("Email is associated with existing account!!!")
        #if email is validated,return it to be stored
        return submitted_email 

class UserLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs=GENERAL_STYLE_ATTRS)
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs=GENERAL_STYLE_ATTRS)
    )