from django.db import models

class ProductModel(models.Model):

    name = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.FloatField()
    discount_percent = models.FloatField()
    tax_percent = models.FloatField()
    final_price = models.FloatField()
    subtotal = models.FloatField()
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    def __str__(self):
        return self.name
    

 


