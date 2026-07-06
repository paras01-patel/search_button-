from django.db import models

class Product(models.Model):

    CATEGORY = (
        ('Fashion', 'Fashion'),
        ('Electronics', 'Electronics'),
    )

    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY)
    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name