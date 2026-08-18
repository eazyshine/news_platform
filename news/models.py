from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=45, unique=True)


    def __str__(self):
        return self.name()



class Post(models.Model):
    title = models.CharField(max_length=250)
    description = models.CharField(max_length=300, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    image = models.ImageField(upload_to='posts/', blank=True)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    