from rest_framework import generics, viewsets
from .models import Category, Product, ProductImage
from .serializers import (
    CategoryListSerializer,
    CategoryDetailSerializer,
    ProductListSerializer,
    ProductDetailSerializer,
    ProductImageSerializer
)
from .pagination import ProductPagination
from django_filters.rest_framework import DjangoFilterBackend
from .filter import Productfilter
from rest_framework.filters import SearchFilter,OrderingFilter

class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer


class CategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer


class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializer
    pagination_class = ProductPagination
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_class = Productfilter
    search_fields = ['article_number']
    ordering_fields = ['price', 'created_date']


class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
