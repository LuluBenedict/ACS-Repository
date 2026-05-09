from django.db import models
from django.contrib.auth.models import User

class Workspace(models.Model):
    DOMAIN_CHOICES = [
        ('WATER', 'Urban Water Management'),
        ('ENERGY', 'Energy Systems'),
        ('WASTE', 'Waste Management'),
        ('TRANSPORT', 'Transport & Mobility'),
        ('FOOD', 'Food Systems'),
        ('BIODIVERSITY', 'Biodiversity'),
        ('GOVERNANCE', 'Governance & Policy'),
    ]
    
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    iuc_domain = models.CharField(max_length=50, choices=DOMAIN_CHOICES, default='WATER', null=True, blank=True)  # Ongeza null=True
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_workspaces')
    members = models.ManyToManyField(User, related_name='workspaces', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Document(models.Model):
    DOC_TYPES = [
        ('FIELD_NOTE', 'Field Note'),
        ('DRAFT', 'Draft Publication'),
        ('REPORT', 'Interim Report'),
    ]
    
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=500)
    document_type = models.CharField(max_length=50, choices=DOC_TYPES, default='FIELD_NOTE')
    file = models.FileField(upload_to='workspace_docs/%Y/%m/')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title