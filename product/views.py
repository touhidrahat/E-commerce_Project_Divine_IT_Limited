import django
from django.db.models import Q
from django.shortcuts import render
from django.shortcuts import render
from django.views import generic
from .models import Product, Category, Slider
from cart.carts import Cart


# Create your views here.

class Home(generic.TemplateView):
    template_name = 'home.html'
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context.update({
            'featured_categories': Category.objects.filter(featured=True),
            'featured_products': Product.objects.filter(featured=True),
            'sliders': Slider.objects.filter(show=True),
        })
        return context
    
class ProductDetail(generic.DetailView):
    model = Product
    template_name = 'product/product-details.html'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_products'] = self.get_object().related
        return context
    
class CategoryDetail(generic.DetailView):
    model = Category
    template_name = 'product/category-details.html'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = self.get_object().products.all()
        return context
    
class ProductList(generic.ListView):
    model = Product
    template_name = 'product/product-list.html'
    context_object_name = 'object_list'
    
    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)
    
class SearchProducts(generic.ListView):
    def get(self, *args, **kwargs):
        key = self.request.GET.get('key', '')
        products = Product.objects.filter(
            Q(title__icontains=key) | Q(category__title__icontains=key)
        )
        context = {
            'products': products,
            'key': key,
        }
        return render(self.request, 'product/search-products.html', context)