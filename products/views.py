from django.shortcuts import render
from rest_framework import generics
# from rest_framework.permissions import IsAdminUser, IsAuthenticated
from .models import Address, Customer, Product
from .serializers import ProductSerializer, AddressSerializer, CustomerSerializer
# from django.views.decorators.http import require_POST
from rest_framework.views import APIView
from .forms import TestMiddlewareForm
from django.http import HttpResponse


# Create your views here.
class ProductList(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    # permission_classes = [IsAuthenticated]


class CustomerDetails(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    # permission_classes = [IsAdminUser]

class CustomerAddress(generics.ListAPIView):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer
    # permission_classes = [IsAdminUser]


class TestingMiddleware(APIView):
    def get(self, request):
        form = TestMiddlewareForm()
        return render(request, 'test-middleware.html', {'form': form})
    
    def post(self, request):
        # form = TestMiddlewareForm(request.POST)
        # return render(request, 'test-middleware.html', {'form': form})
        # return HttpResponse("Response from server to client")
        return HttpResponse("")


def homepage(request):
    return render(request, 'home.html')
