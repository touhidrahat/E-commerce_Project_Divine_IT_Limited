from django.db import models
from product.models import Product
from django.conf import settings
# Create your models here.

class OrderItem(models.Model):
    product = models.ForeignKey(Product, related_name='ordered', on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()
    
    class Meta:
        ordering = ['-id']

    def __str__(self):  
        return f"{self.product.title} x {self.product.quantity}"

class Order(models.Model):
    STATUS = ('Received', 'On the way', 'Delivered')
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='orders', on_delete=models.CASCADE)
    order_items = models.ManyToManyField(OrderItem)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    city = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    address = models.TextField(max_length=255)
    total = models.DecimalField(max_digits=8, decimal_places=2)
    paid = models.BooleanField(default=True)
    transaction_id = models.UUIDField(unique=True)
    status = models.CharField(max_length=20, choices=list(zip(STATUS, STATUS)))
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at'] 
    def __str__(self) -> str: 
        return self.first_name + " " + self.last_name