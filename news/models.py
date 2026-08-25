from django.db import models
from django.contrib.sessions.models import Session

class Category(models.Model):
    name = models.CharField(max_length=45, unique=True)


    def __str__(self):
        return self.name

   
class LikeSession(models.Model):
    # Brauzer sessiya kalitini oddiy matn qilib saqlaymiz
    session_key = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.session_key
    

class Post(models.Model):
    title = models.CharField(max_length=250)
    description = models.CharField(max_length=300, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null=False, blank=False)
    image = models.ImageField(upload_to='posts/', blank=True)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(LikeSession, related_name='liked_posts',blank=True)
    views_count = models.PositiveIntegerField(default=0)

    @property
    def like_quentity(self):
        return self.likes.count()
    
    def __str__(self):
        return self.title



class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=100, default='Anonim')
    session_key = models.CharField(max_length=40, blank=True, null=True)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=True)

    def __str__(self):
        return self.post
    
    class Meta:
        ordering = ['-created_at']
        db_table = 'comment'
