from rest_framework import status
from rest_framework import viewsets
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from apps.categories.models import Category
from apps.categories.serializers import CategorySerializer
from apps.categories.constants import CATEGORY_DELETE_SUCCESS

# Create your views here.


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer

    def destroy(self, request, pk=None):

        category = get_object_or_404(self.get_queryset(), pk=pk)

        category.is_active = False
        category.save(update_fields=['is_active'])

        return Response({'message': CATEGORY_DELETE_SUCCESS}, status=status.HTTP_204_NO_CONTENT)
