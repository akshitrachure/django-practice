from rest_framework import serializers
from .models import Product, Customer, Address


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ('city', 'state')


    # customers = CustomerSerializer(many=True, read_only=True)
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('name', 'description', 'price')


class CustomerSerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True)
    products = ProductSerializer(many=True, read_only=True)
    class Meta:
        model = Customer
        fields = ('firstName', 'lastName', 'address', 'products')



