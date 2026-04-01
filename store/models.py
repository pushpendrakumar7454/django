from django.db import models
from category.models import Category

from django.urls import reverse




class Product(models.Model):
    product_name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(max_length=500, blank=True)
    price = models.IntegerField()
    images = models.ImageField(upload_to='photos/products')
    stock = models.IntegerField()
    is_availability = models.BooleanField(default=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name
    
    
    def get_url(self):
        return reverse('product_detail',args=[self.category.slug,self.slug])
class ProductGallery(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="gallery")
    image = models.ImageField(upload_to='photos/products/gallery')

    def __str__(self):
        return self.product.product_name   
variations_category_choice=(
    ('color','color'),
    ('size', 'size')
)   


class VariationManager(models.Manager):
    def colors(self):
        return self.filter(variations_category='color', is_active=True)
    def sizes(self):
        return self.filter(variations_category='size', is_active=True)

   


class Variations(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    variations_category=models.CharField(max_length=100,choices=variations_category_choice)
    varitions_value=models.CharField(max_length=200)
    is_active=models.BooleanField(default=True)
    created_date=models.DateTimeField(auto_now=True)
    objects=VariationManager()
    def __str__(self):
        return self.varitions_value

    

