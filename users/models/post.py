from django.db import models
from .user import User


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', db_index=True)
    title = models.CharField(max_length=255, db_index=True)
    body = models.TextField()

    class Meta:
        db_table = 'posts'
        ordering = ['-id']  # en yeni postlar için 

    def __str__(self):
        return self.title

