# Register your models here.
from django.contrib import admin
from .models import Product, Order, Profile
admin.site.site_header = 'ObazInventory Dashboard'  # to change the dashboard header

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'quantity']
    list_filter = ['category'] # to filter by category

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['product', 'customer', 'order_quantity', 'date']

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['customer','address','phone', 'image']



