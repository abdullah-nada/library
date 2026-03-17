from django.db import models

from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.


class Author(models.Model):
    name= models.CharField(max_length=50)
    brith_date=models.DateField()
    biography=models.TextField(max_length=400)

    def __str__(self):
        return self.name


class Book(models.Model):
    author=models.ForeignKey(Author,on_delete=models.CASCADE,related_name='book')
    title=models.CharField(max_length=50)
    publication_date=models.DateField()
    price=models.DecimalField(max_digits=10, decimal_places=5)

    def __str__(self):
        return self.title
    

class Review(models.Model):
    book=models.ForeignKey(Book, on_delete=models.CASCADE,related_name='rating')
    reviewer_name=models.CharField(max_length=50)
    content=models.TextField(max_length=50)
    rating=models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
  

    def __str__(self):
        return f"{self.book.title} {self.rating} {self.reviewer_name}"
        


  

