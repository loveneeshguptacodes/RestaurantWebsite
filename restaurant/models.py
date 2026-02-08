from django.db import models

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Starters', 'Starters'),
        ('Main Course', 'Main Course'),
        ('Desserts', 'Desserts'),
        ('Drinks', 'Drinks'),
    ]
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Main Course')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.category})"


class Reservation(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    num_people = models.IntegerField()

    def __str__(self):
        return f"{self.name} - {self.date} at {self.time}"
