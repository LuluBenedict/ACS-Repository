from django.db import models
from django.contrib.auth.models import User

class Dataset(models.Model):
    DOMAINS = [
        ('WATER', 'Water Management'),
        ('ENERGY', 'Energy Systems'),
        ('WASTE', 'Waste Management'),
        ('TRANSPORT', 'Transport'),
        ('FOOD', 'Food Systems'),
        ('BIODIVERSITY', 'Biodiversity'),
    ]
    
    title = models.CharField(max_length=500)
    description = models.TextField()
    file = models.FileField(upload_to='datasets/')
    domain = models.CharField(max_length=50, choices=DOMAINS)
    keywords = models.CharField(max_length=500, blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    downloads = models.IntegerField(default=0)
    
    def __str__(self):
        return self.title