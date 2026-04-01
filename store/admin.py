from django.contrib import admin
from .models import Product, ProductGallery,Variations


class ProductGalleryInline(admin.TabularInline):
    model = ProductGallery
    extra = 1


class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'product_name',
        'price',
        'stock',
        'category',
        'created_date',
        'modified_date',
        'is_availability'
    )
    prepopulated_fields = {'slug': ('product_name',)}
    inlines = [ProductGalleryInline]


admin.site.register(Product, ProductAdmin)

class VariationAdmin(admin.ModelAdmin):
    list_display = ('product','variations_category','varitions_value','is_active')
    list_editable = ('is_active',)
    list_filter = ('product','variations_category','varitions_value','is_active')

admin.site.register(Variations, VariationAdmin)
