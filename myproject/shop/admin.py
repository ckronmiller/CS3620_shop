from django.contrib import admin
from .models import Product, Category, Tag


class ProductInline(admin.TabularInline):
    model = Product
    extra = 1


class TagInline(admin.TabularInline):
    model = Product.tags.through
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    inlines = [ProductInline]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_filter = ('products',)
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category')
    list_filter = ('category', 'tags')
    search_fields = ('name', 'description')
    inlines = [TagInline]
