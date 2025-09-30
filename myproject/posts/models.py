from django.db import models

# Create your models here.

class Post(models.Model):
    title = models.CharField(max_length=75)
    body = models.TextField()
    slug = models.SlugField()                       #part of the URL for the posts
    date = models.DateTimeField(auto_now_add=True)  # save the datetime on the day the record is saved

    def __str__(self):                              #This is not a change in the model but a method to be able to call the model
        return self.title
    