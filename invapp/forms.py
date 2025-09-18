from django import forms
from .models import Product 

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product 
        fields = '__all__'
        labels = {
            'name': 'Name',
            'sku': 'SKU',
            'price': 'Price',
            'quantity': 'Quantity',
            'supplier':'Supplier',
        }
        widgets = {
            'product_id': forms.NumberInput(
                attrs = {'Placeholder': 'e.g. 1', 'class':'form-control'}),
            'name': forms.TextInput(
                attrs = {'Placeholder': 'e.g. shirt', 'class':'form-control'}),
            'sku': forms.TextInput(
                attrs = {'Placeholder': 'e.g. S12345', 'class':'form-control'}),
            'price': forms.NumberInput(
                attrs = {'Placeholder': 'e.g. 19.99', 'class':'form-control'}),
            'quantity': forms.NumberInput(
                attrs = {'Placeholder': 'e.g. 10', 'class':'form-control'}), 
            'supplier': forms.TextInput(
                attrs = {'Placeholder': 'e.g. ABC corp', 'class':'form-control'}),    

        }