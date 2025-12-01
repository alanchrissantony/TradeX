from rest_framework import status
from rest_framework import viewsets
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from apps.products.models import Product
from apps.products.serializers import ProductSerializer
from apps.products.constants import PRODUCT_DELETE_SUCCESS


# Create your views here.
class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.filter(is_active=True, category__is_active=True)
    serializer_class = ProductSerializer
    filterset_fields = ['category', 'price', 'created_at']


    def destroy(self, request, pk=None):

        product = get_object_or_404(self.get_queryset(), pk=pk)

        product.is_active = False
        product.save(update_fields=['is_active'])

        return Response({'message': PRODUCT_DELETE_SUCCESS}, status=status.HTTP_204_NO_CONTENT)
