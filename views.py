from django.http import HttpResponse
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return HttpResponse("Product List Page")
