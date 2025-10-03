from django.contrib import admin
from .models import Category, Product, Offer

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "discount_price", "available", "is_featured")
    list_filter = ("category", "available", "is_featured")
    search_fields = ("name",)

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ("title", "product", "discount_percent", "active")
    list_filter = ("active",)
