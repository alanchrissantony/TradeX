from rest_framework import status
from rest_framework import viewsets
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from apps.orders.models import Order, OrderItem
from apps.orders.tasks import update_product_stock
from apps.orders.serializers import OrderSerializer
from apps.orders.constants import OrderCustomMessages
# Create your views here.


class OrderViewset(viewsets.ModelViewSet):

    queryset = Order.objects.all().select_related('user', 'address', 'payment')
    serializer_class = OrderSerializer
    filterset_fields = ['user', 'order_status']

    def destroy(self, request, pk=None):
        order = get_object_or_404(self.get_queryset(), pk=pk)

        order_items = OrderItem.objects.filter(order=order)

        items = []

        for item in order_items:
            items.append({"product": item.product.id,
                         "quantity": item.quantity})

        update_product_stock.delay(items)
        payment = order.payment
        payment.delete()

        return Response({"message": OrderCustomMessages.ORDER_DELETION}, status=status.HTTP_204_NO_CONTENT)
