from rest_framework import serializers

from .models import Order, OrderItem, Product

# Product serializer
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        
        fields = ['name', 'description', 'price', 'stock']
    
    # Validate the price.
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Price must be greater than zero')
        return value

# OrderItem serializer - Nested serializer.
class OrderItemSerializer(serializers.ModelSerializer): 
    product = ProductSerializer(read_only=True)
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'item_subtotal']
    
# Order serializer - Nested serializer.
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True) # Nested serializer
    user = serializers.StringRelatedField()
    
    
    # Sum all price.
    total_price = serializers.SerializerMethodField(method_name='total') # method_name override the default name.
    
    # Define any logic here.
    def total(self, obj):
        order_items = obj.items.all()

        return sum(order_item.item_subtotal for order_item in order_items)
    class Meta:
        model = Order
        fields = ['order_id', 'created_at', 'user', 'status', 'items', 'total_price'] 
        # Remember user is FK.

# Generic serializer to get all products, count of products, max price.
class ProductInfoSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()