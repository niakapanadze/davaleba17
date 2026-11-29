from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200)
    director = models.CharField()
    genre = models.CharField()
    duration = models.IntegerField()
    rating = models.FloatField()
    price = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return f"ეს არის ფილმი - {self.title}"
