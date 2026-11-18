from django.shortcuts import render, redirect
from django.views import generic
from .forms import CheckoutForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import JsonResponse

# Create your views here.

from .models import Order, OrderItem

class Checkout(LoginRequiredMixin, generic.View):
    login_url = reverse_lazy('login')
    def get(self, *args, **kwargs):
        form = CheckoutForm()
        context = {
            'form': form
        }   
        return render(self.request, 'order/checkout.html', context)
    
    def post(self, *args, **kwargs):
        form = CheckoutForm(self.request.POST)
        
        if form.is_valid():
            return JsonResponse({
                'message': True,
                'error': None,
                })
        else:
            return JsonResponse({
                'message': False,
                'error': dict(form.errors),
                })