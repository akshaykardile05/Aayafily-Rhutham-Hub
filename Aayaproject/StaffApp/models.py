from django.db import models

# Create your models here.

class MusicalModel(models.Model):
    CATEGORY_CHOICES = [
        ('Guitar', 'Guitar'), ('Piano', 'Piano'),('Drums', 'Drums'),
        ('Violin', 'Violin'),('Keyboard', 'Keyboard'),('Soundbar', 'Soundbar'),
        ('Other', 'Other'),
    ]
    Category = models.CharField(
        max_length=50,choices=CATEGORY_CHOICES,default='Other')

    Brand = models.CharField(max_length=100, default="unknown")
    Name = models.CharField(max_length=100, default="unknown")
    Rating = models.CharField(max_length=100, default="unknown",
                              help_text="Rating out of 5 (e.g. 4.5)",
                              )
    Rating_count = models.IntegerField(default=0)
    Price = models.IntegerField(help_text="Selling price", default=0)
    Original_price = models.IntegerField(help_text="Original MRP", default=0)
    Discount_percent = models.IntegerField(help_text="Discount in %", default=0)
    Free_delivery = models.BooleanField(default=True)
    Image = models.ImageField(upload_to="media/", default="Unknow")

    def is_valid(self):
        pass




# Create your models here.
