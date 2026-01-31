from django.db.models import Max
# Search filters
from django_filters.rest_framework import DjangoFilterBackend
# Import the Viewset
# Class based view
from rest_framework import filters, generics, status, viewsets
# Function based view
from rest_framework.decorators import api_view
# The pageNumber pagination
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
# APIViews
from rest_framework.views import APIView

# Import filter class
from .filters import InstockFilterBackend, OrderFilter, ProductFilter
from .models import Order, Product, User
from .serializers import (OrderSerializer, ProductInfoSerializer,
                          ProductSerializer)

# Import Viewset Action method
from rest_framework.decorators import action

# List all products using function based views.
@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    
    # serialize the product
    serialize = ProductSerializer(products, many=True)
    return Response(serialize.data)

# List the same products using generic class based view.
class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
# Create the product using APIView
class ProductCreateAPIView(generics.CreateAPIView):
    model = Product
    serializer_class = ProductSerializer

# List and Create product using ListCreate APIView Mixin.
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.order_by('pk') # Prevent the unordering warning.
    serializer_class = ProductSerializer
    
    # Filter against the fields
    filterset_class = ProductFilter
    
    # Search a product in the database. Helpful to search through the cases.
    filter_backends = [
        DjangoFilterBackend, 
        filters.SearchFilter, 
        filters.OrderingFilter,
        #InstockFilterBackend,
    ]
    search_fields = ['name', 'description']
    
    # Filter product from the database in order
    ordering_fields = ['name', 'price', 'stock']
    
    # Perform page pagination to override the default one.
    pagination_class = PageNumberPagination
    pagination_class.page_size = 1
    pagination_class.page_query_param = 'pagenum'
    pagination_class.page_size_query_param = 'size'
    pagination_class.max_page_size = 2 # Control the number of pages user should retrieve.
    
    # Allow only admin to post to the database.
    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method == 'POST':
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()
        
# List the specific product detail using function based view.
@api_view(['GET'])
def product_detail(request, pk):
    try: 
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        Response(status=status.HTTP_404_NOT_FOUND)
        
    # Return the response
    serializer = ProductSerializer(product)
    return Response(serializer.data)

# List the specific product detail using generic class based view.
class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer   
    
# List, Update and Delete specific product using RetrieveUpdateDestroy APIView Mixin.
class ProductRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    # Allow only admin to list, update and delete, data from the database.
    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()

# Get the order list items using function based view.
@api_view(['GET'])
def order_list(request):
    orders = Order.objects.prefetch_related('items__product').all()
    serialize = OrderSerializer(orders, many=True)
    return Response(serialize.data)

# Get the order list items using generic class based view.
class OrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related('items__product').all()
    serializer_class = OrderSerializer

# Make orders using viewsets.
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related('items__product').order_by('order_id')
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    # Filter orders
    filterset_class = OrderFilter
    filter_backends = [DjangoFilterBackend]

    # Get orders that are tied to specific authenticated user.
    @action(
        detail=False, 
        methods=['get'], 
        url_path='user-orders',
    )
    def user_orders(self, request):
        orders = self.get_queryset().filter(user=request.user)
        serialize = self.get_serializer(orders, many=True)
        return Response(serialize.data)

# User order list API using class based view
class UserOrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer
    
    # Performa permission access here.
    permission_classes = [IsAuthenticated]
    
    # Override the queryset method with dynamic filtering. Display each officier's cases.
    def get_queryset(self):
        qs = super().get_queryset()
        return qs.filter(user=self.request.user)

# Get all products from the database, and display the total and their max price using function based view.
@api_view(['GET'])
def product_info(request):
    products = Product.objects.all()
    serialize = ProductInfoSerializer({
        'products' : products,
        'count' : len(products),
        'max_price' : products.aggregate(max_price=Max('price'))['max_price']
    })
    return Response(serialize.data)

# Get all products from the database, and display the total and their max price using APIView.
class ProductInfoAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serialize = ProductInfoSerializer({
            'products' : products,
            'count' : len(products),
            'max_price' : products.aggregate(max_price=Max('price'))['max_price']
        })
        return Response(serialize.data)