from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Products(models.Model):
    name=models.CharField(max_length=120)
    desc=models.TextField()
    price=models.DecimalField(max_digits=12,decimal_places=2)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    color=models.CharField(max_length=20,blank=True,null=True)
    created_at=models.DateField()
    material=models.CharField(max_length=50)
    joined_at=models.DateTimeField(auto_now_add=True)
    country=models.CharField(max_length=30,blank=True,null=True)

    def __str__(self):
        return self.name
