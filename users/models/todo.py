from django.db import models
from .user import User


class Todo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos', db_index=True)
    title = models.CharField(max_length=255, db_index=True)
    completed = models.BooleanField(default=False, db_index=True)  # filtreleme için index (geliştirilebilir)

    class Meta:
        db_table = 'todos'
        ordering = ['id']

    def __str__(self):
        return self.title

