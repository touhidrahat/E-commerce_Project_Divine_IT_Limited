from django import forms

class CheckoutForm(forms.Form):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50)
    email = forms.EmailField()
    city = forms.CharField(max_length=100)
    zip_code = forms.CharField(max_length=20)
    address = forms.CharField(widget=forms.Textarea, max_length=255)