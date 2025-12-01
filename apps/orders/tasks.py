from celery import shared_task

from apps.products.models import Product
from apps.orders.models import OrderItem, Order




@shared_task(name='create_order')
def create_order(order_id, items):

    print(items)

    order_items = []
    updated_products = []

    product_ids = [i['product'] for i in items]
    product_queryset = Product.objects.in_bulk(product_ids)

    order = Order.objects.get(id=order_id)

    for item in items:
        
        product = product_queryset[item['product']]
        quantity = item.get('quantity')

        product.stock -= quantity

        updated_products.append((product))
        order_items.append(OrderItem(product=product, quantity=quantity, order=order))

    OrderItem.objects.bulk_create(order_items)
    Product.objects.bulk_update(updated_products, ['stock'])


@shared_task(name='update_product_stock')
def update_product_stock(items):
    
    product_ids = [i["product"] for i in items]
    updated_products = []

    products = Product.objects.in_bulk(product_ids)

    for item in items:

        product = products[item['product']]
        product.stock += item['quantity']

        updated_products.append((product))

    Product.objects.bulk_update(updated_products, ['stock'])

    