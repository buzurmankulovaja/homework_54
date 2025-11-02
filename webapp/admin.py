from django.contrib import admin
from webapp.models import Category, Product

admin.site.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ['name']
    fields = ('name', 'description')

admin.site.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'image', 'created_at', 'updated_at')
    list_filter = ['category']
    search_fields = ('name', 'description')
    fields = ('name', 'description', 'category', 'price', 'image', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')





