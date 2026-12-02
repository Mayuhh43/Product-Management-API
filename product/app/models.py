from django.db import models

# Create your models here.

class CategoryChoices(models.TextChoices):

    GROCERIES = 'groceries', 'groceries'

    ELECTRONICS = 'electronics', 'electronics'

class Product(models.Model):

    name = models.CharField(max_length=20)

    code = models.CharField(max_length=20)

    price = models.FloatField(max_length = 100)

    stock = models.IntegerField()

    category =  models.CharField(choices= CategoryChoices.choices)

    def __str__(self):

        return self.name

    class Meta:

        verbose_name =  'Products'

        verbose_name_plural =  'Products'



    


