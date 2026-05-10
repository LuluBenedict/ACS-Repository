from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Milestone(models.Model):
    DOMAIN_CHOICES = [
        ('WATER', 'Urban Water Management'),
        ('ENERGY', 'Energy Systems'),
        ('WASTE', 'Waste Management'),
        ('TRANSPORT', 'Transport & Mobility'),
        ('FOOD', 'Food Systems'),
        ('BIODIVERSITY', 'Biodiversity'),
        ('GOVERNANCE', 'Governance & Policy'),
    ]
    
    STATUS_CHOICES = [
        ('NOT_STARTED', 'Not Started'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('DELAYED', 'Delayed'),
    ]
    
    title = models.CharField(max_length=500)
    description = models.TextField(blank=True, default='')
    iuc_domain = models.CharField(max_length=50, choices=DOMAIN_CHOICES, default='WATER')
    target_date = models.DateField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='NOT_STARTED')
    is_completed = models.BooleanField(default=False)
    completed_date = models.DateField(null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_milestones', null=True, blank=True)  # Changed
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    
    def __str__(self):
        return self.title
    
    @property
    def progress(self):
        if self.is_completed:
            return 100
        elif self.status == 'IN_PROGRESS':
            return 50
        elif self.status == 'NOT_STARTED':
            return 0
        else:
            return 25

class ResearchOutput(models.Model):
    OUTPUT_TYPE_CHOICES = [
        ('PUBLICATION', 'Journal Publication'),
        ('CONFERENCE', 'Conference Paper'),
        ('PHD', 'PhD Completion'),
        ('REPORT', 'Technical Report'),
    ]
    
    title = models.CharField(max_length=500)
    output_type = models.CharField(max_length=50, choices=OUTPUT_TYPE_CHOICES)
    milestone = models.ForeignKey(Milestone, on_delete=models.SET_NULL, null=True, blank=True, related_name='outputs')
    authors = models.CharField(max_length=500, blank=True)
    publication_date = models.DateField(null=True, blank=True)
    doi = models.CharField(max_length=100, blank=True)
    link = models.URLField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='research_outputs', null=True, blank=True)  # Changed
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} ({self.get_output_type_display()})"