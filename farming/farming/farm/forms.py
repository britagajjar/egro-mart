from django import forms
from .models import Farmer, Produce, Sale
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Order


class FarmerForm(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = '__all__'


class ProduceForm(forms.ModelForm):
    class Meta:
        model = Produce
        fields = '__all__'


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = '__all__'


class RegisterForm(UserCreationForm):

    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class OrderForm(forms.ModelForm):

    class Meta:
        model = Order
        fields = '__all__'

        widgets = {
            'customer_name': forms.TextInput(
                attrs={'class':'form-control'}
            ),

            'product_name': forms.TextInput(
                attrs={'class':'form-control'}
            ),

            'quantity': forms.NumberInput(
                attrs={'class':'form-control'}
            ),

            'status': forms.Select(
                attrs={'class':'form-control'}
            ),
        }