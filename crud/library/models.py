from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    created_date = models.DateTimeField(auto_now_add=True,null=True)  
    
    def __str__(self):
        return self.name
    
class Category(models.Model):
    name = models.CharField(max_length=100)
    created_date = models.DateTimeField(auto_now_add=True,null=True)  
    
    def __str__(self):
        return self.name
    
class Publisher(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100) 
    created_date = models.DateTimeField(auto_now_add=True,null=True)  
    
    def __str__(self):
        return self.name
    
class Book(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    copies = models.IntegerField()
    author = models.ForeignKey(Author, on_delete= models.SET_NULL, null=True)
    category = models.ForeignKey(Category, on_delete= models.SET_NULL, null=True)
    publisher = models.ForeignKey(Publisher, on_delete= models.SET_NULL, null=True)
    image = models.ImageField(upload_to='books/', null=True,blank=True)
    visible = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
    
class Borrow(models.Model):
    book = models.ForeignKey(Book, on_delete= models.SET_NULL, null=True)  
    borrower_name = models.CharField(max_length=100)
    borrow_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField()
    visible = models.BooleanField(default=True)
    
    def __str__(self):
        return self.borrower_name
    
      