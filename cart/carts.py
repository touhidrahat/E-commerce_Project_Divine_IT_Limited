from django.conf import settings

from product.models import Product

class Cart(object):
    def __init__(self, request) -> None:
        self.session = request.session
        self.cart_id = settings.CART_ID
        cart = self.session.get(self.cart_id)
        self.cart = self.session[self.cart_id] = cart if cart else {}
    
    def update(self, product_id, quantity=1):
        product = Product.objects.get(id=product_id)
        product_id = str(product_id)

        self.cart.setdefault(product_id, {'quantity': 0})

        updated_quantity = self.cart[product_id]['quantity'] + quantity
        self.cart[product_id]['quantity'] = updated_quantity
        self.cart[product_id]['subtotal'] = updated_quantity * float(product.price)

        if updated_quantity < 1:
            del self.cart[product_id]

        self.save()

    
    def __iter__(self):
        products = Product.objects.filter(id__in=list(self.cart.keys()))
        cart = self.cart.copy()
        
        for item in products:
            product = Product.objects.get(id=item.id)
            cart[str(item.id)] ['product'] = {
                "id": item.id,
                "title": item.title, 
                "category": item.category.title,
                "price": float(item.price),
                "thumbnail": item.thumbnail,   
                "slug": item.slug,
            }
            yield cart[str(item.id)]
            
    def save(self):
        self.session.modified = True
        
    def __len__(self):
        return len(list(self.cart.keys()))
    
    def clear(self):
        try:
            del self.session[self.cart_id]  
        except KeyError:
            pass
        self.save() 
    
    def restore_after_logout(self, cart={}):
        self.cart = self.session[self.cart_id] = cart
        self.save()
    
    def total(self):
        amount =sum(product['subtotal'] for product in self.cart.values())
        return amount