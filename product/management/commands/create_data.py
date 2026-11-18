import requests
from django.utils.text import slugify
from django.core.management.base import BaseCommand
from product.models import Category, Product

class Command(BaseCommand):
    def handle(self, *args, **options):
        print("Creating sample categories and products...")

        response = requests.get('https://fakestoreapi.com/products')
        data = response.json()  

        for product in data:
            category, _ = Category.objects.get_or_create(
                title=product['category'],
                slug=slugify(product['category']),
                featured=True,
            )

            Product.objects.create(
                category=category,
                title=product['title'],
                slug=slugify(product['title']),
                price=product['price'],
                description=product['description'],
                thumbnail=product['image'],
                featured=True,
            )

        print("Sample categories and products created successfully.")
