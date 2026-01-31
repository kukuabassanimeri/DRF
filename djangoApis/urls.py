from django.urls import path
from . import views
app_name = 'djangoApis'

# Using the viewset urls
from rest_framework.routers import DefaultRouter

urlpatterns = [
    # Using function based view
    path('products/', views.product_list, name='product-list'),
    path('products/info/', views.product_info, name='product-info'),
    path('products/<int:pk>/', views.product_detail, name='product-detail'),
    path('orders/', views.order_list, name='orders'),
    
    # Using generic class based view
    path('product-list/', views.ProductListAPIView.as_view(), name='productlistapiview'),
    path('product-detail-view/<int:pk>/', views.ProductDetailAPIView.as_view(), name='productdetailview'),
    path('orderlist/', views.OrderListAPIView.as_view(), name='order-list'),
    path('useroder/', views.UserOrderListAPIView.as_view(), name='user-order'),
    
    # Using the APIView method
    path('productinfo/', views.ProductInfoAPIView.as_view(), name='productinfo'),
    path('product/create/', views.ProductCreateAPIView.as_view(), name='product-create'),
    path('product/list/create/', views.ProductListCreateAPIView.as_view(), name='product-list-create'),
    path('retrieveupdatedestroy/<int:pk>/', views.ProductRetrieveUpdateDestroyAPIView.as_view(), name='retrieve-update-destroy')
]

# Using the viewset urls
router = DefaultRouter()
router.register(r'myorders', views.OrderViewSet, basename='my-orders')
urlpatterns += router.urls