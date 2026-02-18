from django.db import models
class DigitalCookBook(models.Model):
    id=models.IntegerField(primary_key=True)
    title=models.CharField(max_length=100)
    ingredients=models.JSONField(default=list)
    instructions=models.JSONField(default=list )
    image=models.ImageField(null=True,upload_to='images/')


# Create your models here.
