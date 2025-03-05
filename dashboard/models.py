from django.db import models
from django.contrib.auth.models import User

# Create your models here.
Category = (
    ('Food', 'Food'),
    ('Manure', 'Manure'),
    ('Herbicide', 'Herbicide'),
  
)

class Product(models.Model):
    name = models.CharField(max_length = 100)
    category = models.CharField(max_length = 20, choices = Category)
    quantity = models.PositiveIntegerField()

    class Meta:
        verbose_name_plural = 'Product'

    def __str__(self):
        return f'{self.name}'
    
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete = models.CASCADE)
    customer = models.ForeignKey(User,models.CASCADE)
    order_quantity = models.PositiveBigIntegerField(null = True)
    date = models.DateTimeField(auto_now_add = True)

    class Meta:
        verbose_name_plural = 'Order'

    def __str__(self):
        return f'{self.product} ordered by {self.customer.username}'
    

#to create model for profile
class Profile(models.Model):
    customer = models.OneToOneField(User, on_delete=models.CASCADE, null = True)
    address = models.CharField(max_length = 200, null = True)
    phone = models.CharField(max_length = 20, null = True)
    image = models.ImageField(default = 'avatar.jpg', upload_to = 'Profile_Images' )
    
    class Meta:
        verbose_name_plural = 'Profile'

    def __str__(self):
        return f'{self.customer.username}-Profile'



