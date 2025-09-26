from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name="homepage"),
    path('products/', views.ProductList.as_view(), name="products"),
    path('customer-names/', views.CustomerDetails.as_view(), name="customer-names"),
    path('customer-address/', views.CustomerAddress.as_view(), name="customer-address"),
    path('testing_middleware', views.TestingMiddleware.as_view(), name="testing-middleware"),
]
