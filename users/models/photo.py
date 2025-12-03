from django.db import models
from .album import Album


class Photo(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='photos', db_index=True)
    title = models.CharField(max_length=255, db_index=True)
    url = models.URLField()
    thumbnail_url = models.URLField()

    class Meta:
        db_table = 'photos'
        ordering = ['id']

    def __str__(self):
        return self.title

