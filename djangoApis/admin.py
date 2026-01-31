from django.contrib import admin
from .models import User, Product, Order, OrderItem

# Admin should add items dynamically.
class OrderIteminline(admin.TabularInline):
    model = OrderItem

class OrderAdmin(admin.ModelAdmin):
    inlines = [
        OrderIteminline
    ]
    
admin.site.register(User)
admin.site.register(Product)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem)
