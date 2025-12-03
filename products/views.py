from django.shortcuts import render
from django.http import HttpResponse
from .models import Products,Category
# Create your views here.
def home_page(request):
    categories= Category.objects.all()
    context={'categories':categories}
    return render(request,'home_page.html',context)

def products_func(request,pk):
    products = Products.objects.filter(category__id=pk)
    return render(request,'products.html',context={'products':products})


def detail_product(request,pk):
    product=Products.objects.filter(pk=pk).first()
    return render(request,'detail.html', {'product':product})

# o'zgarish