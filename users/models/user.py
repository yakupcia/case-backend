from django.db import models


class User(models.Model):
    name = models.CharField(max_length=255, db_index=True)
    username = models.CharField(max_length=100, unique=True, db_index=True)
    email = models.EmailField(unique=True, db_index=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    
    # address field
    address_street = models.CharField(max_length=255, blank=True, null=True)
    address_suite = models.CharField(max_length=100, blank=True, null=True)
    address_city = models.CharField(max_length=100, blank=True, null=True)
    address_zipcode = models.CharField(max_length=20, blank=True, null=True)
    address_geo_lat = models.CharField(max_length=50, blank=True, null=True)
    address_geo_lng = models.CharField(max_length=50, blank=True, null=True)
    
    # company field
    company_name = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = 'users'
        ordering = ['id']
        indexes = [
            models.Index(fields=['username', 'email']), 
        ]

    def __str__(self):
        return self.username

