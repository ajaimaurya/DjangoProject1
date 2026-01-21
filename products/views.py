from django.shortcuts import render

from rest_framework import generics
from .models import Product
from .serializers import ProductSeriallizer
# Create your views here.

class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSeriallizer

