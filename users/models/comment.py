from django.db import models
from .post import Post


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', db_index=True)
    name = models.CharField(max_length=255)
    email = models.EmailField(db_index=True)  # email ile arama
    body = models.TextField()

    class Meta:
        db_table = 'comments'
        ordering = ['id']

    def __str__(self):
        return f"{self.name} - {self.post.title}"

