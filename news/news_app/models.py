from django.db import models
from datetime import datetime

# Create your models here.

class news_category(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(null=False,blank=False)
    date = models.DateTimeField(default=datetime.now,blank=True)
    file = models.FileField(null=True)

    def __str__(self):
        return self.name

class news_sub_category(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(null=False,blank=False)
    category=models.ForeignKey(news_category,on_delete=models.CASCADE,default=True,null=False)
    date = models.DateTimeField(default=datetime.now,blank=True)
    file = models.FileField(null=True)

    def __str__(self):
        return self.name


class logo(models.Model):
    name = models.CharField(max_length=100)
    image=models.ImageField(null=False,blank=False)
    file=models.FileField(null=True)

    def __str__(self):
        return self.name



class contractus(models.Model):
    name = models.CharField(max_length=100)
    Email = models.EmailField()
    phone_number = models.IntegerField(max_length=12)
    message = models.TextField()

    def __str__(self):
        return self.name

class News_app(models.Model):
    image = models.ImageField(null=False, blank=False)
    name = models.CharField(max_length=200, null=False, blank=False)
    category = models.ForeignKey(news_category, on_delete=models.CASCADE, default=True, null=False)
    subcategory=models.ForeignKey(news_sub_category,on_delete=models.CASCADE,default=True,null=False)
    description = models.TextField()
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=datetime.now, blank=True)
    file= models.FileField(null=True)


    def __str__(self):
        return  self.name





