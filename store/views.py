# from django.shortcuts import render

# Create your views here.
# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Welcome to My E-commerce Store")
# from django.shortcuts import render
# from .models import Product

# def home(request):
#     products = Product.objects.all()
#     return render(request, 'home.html', {'products': products})
from django.shortcuts import render
from .models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})
def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'product.html', {'product': product})
def cart(request):
    return render(request, 'cart.html')