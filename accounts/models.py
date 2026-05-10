from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    ROLE_CHOICES = [
        ('RESEARCHER', 'Researcher'),
        ('STUDENT', 'PhD Student'),
        ('MANAGER', 'Manager'),
        ('PARTNER', 'Flemish Partner'),
        ('REVIEWER', 'External Reviewer'),
    ]
    
    DOMAIN_CHOICES = [
        ('WATER', ' Urban Water Management'),
        ('ENERGY', 'Energy Systems'),
        ('WASTE', 'Waste Management'),
        ('TRANSPORT', ' Transport & Mobility'),
        ('FOOD', 'Food Systems'),
        ('BIODIVERSITY', ' Biodiversity'),
        ('GOVERNANCE', 'Governance & Policy'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='RESEARCHER')
    research_domain = models.CharField(max_length=50, choices=DOMAIN_CHOICES, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    institution = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()