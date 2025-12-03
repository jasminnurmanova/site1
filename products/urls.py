from django.urls import path
from .views import home_page, detail_product,products_func

urlpatterns = [
    path('', home_page, name='home_page'),
    path('detail/<int:pk>/', detail_product, name='detail'),
    path('products/,<int:pk>',products_func,name='products')
]
