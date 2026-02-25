from django.db import models

# Create your models here.
class Testimonial(models.Model):
    name = models.CharField(max_length=120)
    message = models.TextField()
    image = models.ImageField(upload_to="testimonials/")
    rating = models.IntegerField(default=5)