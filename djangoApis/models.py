from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

# Create user model
class User(AbstractUser):
    pass

# Create product model
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField() # Must be either positive or zero
    image = models.ImageField(upload_to='images/', blank=True, null=True)

    @property # define method that can be access like the attributes.
    def in_stock(self):
        return self.stock > 0
    
    def __str__(self):
        return self.name

# Create the order model
class Order(models.Model):
    # Define different choices
    class StatusChoice(models.TextChoices):
        PENDING = 'Pending'
        CONFIRM = 'Confirm'
        CANCELLED = 'Cancel'
        
    # Add fields to the model
    order_id  = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False) # Stores universally unique identifier
    
    user = models.ForeignKey(User, on_delete=models.CASCADE) # Pass user as foreign key to the order
    
    '''
    One user can have many orders.
    One order belongs to one user.
    '''
    created_at = models.DateTimeField(auto_now_add=True)
    
    status = models.CharField(
        max_length=10, 
        choices=StatusChoice.choices,
        default=StatusChoice.PENDING # Make the order pending by default.
    )
    
    # Pass product as foreign key to the order
    product = models.ManyToManyField(Product, through='OrderItem', related_name='order')
    
    '''
    An order can contain many products.
    A product can appear in many orders.
    But I want to store quantity in the order table through OrderItem as the middle table.
    '''
    
    def __str__(self):
        return f'Order {self.order_id} by {self.user.username}'

# Order Item model
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    
    '''
    The bridge table.
    It stores order_id, product_id, and quantity.
    
    Order is the parent.
    OrderItem is the child.
    Product is reference by OrderItem.
    '''
    
    @property
    def item_subtotal(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return f'{self.quantity} X {self.product.name} in Order {self.order.order_id}'
    