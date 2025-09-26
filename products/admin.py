from django.contrib import admin
from .models import Customer, Address, Product

# Register your models here.
admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Address)
