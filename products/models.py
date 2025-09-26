from django.db import models

# Create your models here. 

class Address(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.city}, {self.state}"
    
    class Meta:
        verbose_name = "Address"
        verbose_name_plural = "Address"
    

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
    
    
class Customer(models.Model):
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)
    address = models.ForeignKey(Address, on_delete=models.CASCADE, related_name='customers')
    products = models.ManyToManyField(Product, related_name='customers')

    def __str__(self):
        return f"{self.firstName} {self.lastName}"


