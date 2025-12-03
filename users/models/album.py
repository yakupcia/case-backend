from django.db import models
from .user import User


class Album(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='albums', db_index=True)
    title = models.CharField(max_length=255, db_index=True)

    class Meta:
        db_table = 'albums'
        ordering = ['id']

    def __str__(self):
        return self.title

