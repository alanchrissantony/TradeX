from rest_framework import serializers

from apps.orders.tasks import create_order
from apps.orders.constants import OrderCustomMessages
from apps.orders.models import Payment, Order, OrderItem
from apps.orders.constants import PAYMENT_METHOD, PAYMENT_STATUS


class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payment
        fields = '__all__'


class OrderItemserializer(serializers.ModelSerializer):

    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']

    def validate(self, attrs):
        
        product = attrs.get('product')
        quantity = attrs.get('quantity')

        if quantity > product.stock:
            raise serializers.ValidationError(
                OrderCustomMessages.VALIDATE_PRODUCT_QUANTITY)
        
        return attrs



class OrderSerializer(serializers.ModelSerializer):

    payment_method = serializers.ChoiceField(
        choices=PAYMENT_METHOD, write_only=True)
    items = OrderItemserializer(many=True, write_only=True)

    class Meta:
        model = Order
        fields = ['address', 'payment_method', 'items', 'id']

    def calculate_total(self, items):
        total = 0

        for item in items:
            product = item.get('product')
            quantity = item.get('quantity')
            item['product'] = product.id

            total += product.price * quantity
        return total

    def create(self, validated_data):

        payment_method = validated_data.pop('payment_method')
        user = self.context['request'].user
        items = validated_data.pop('items')

        total = self.calculate_total(items)

        payment_status = PAYMENT_STATUS.SUCCESS if payment_method != PAYMENT_METHOD.CASH else PAYMENT_STATUS.PENDING

        payment = Payment.objects.create(
            user=user,
            payment_method=payment_method,
            payment_status=payment_status,
            amount=total
        )

        order = Order.objects.create(
            payment=payment, user=user, **validated_data)
        
        create_order.delay(order.id, items)

        return order
