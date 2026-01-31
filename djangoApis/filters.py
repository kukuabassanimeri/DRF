import django_filters
from .models import Product, Order
from rest_framework import filters

# Perform custom filtering, only the products that belong to the user will be return.
class InstockFilterBackend(filters.BaseFilterBackend):
    def filter_queryset(self, request, queryset, view):
        return queryset.filter(stock__gt=10)

# Filter products from the database
class ProductFilter(django_filters.FilterSet):
    class Meta:
        model = Product
        fields = {
            'name': ['exact', 'contains'],
            'price': ['exact', 'lt', 'gt', 'range']
        }

# Order filter
class OrderFilter(django_filters.FilterSet):
    # Override the date order was made
    created_at = django_filters.DateFilter(field_name='created_at__date')
    
    class Meta:
        model = Order
        fields = {
            'status': ['exact'],
            'created_at': ['lt', 'gt', 'exact']
        }