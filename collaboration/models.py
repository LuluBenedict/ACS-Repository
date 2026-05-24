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
    iuc_domain = models.CharField(max_length=50, choices=DOMAIN_CHOICES, default='WATER')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_workspaces')
    members = models.ManyToManyField(User, related_name='workspaces', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    def get_iuc_domain_display(self):
        domain_display = {
            'WATER': '💧 Urban Water Management',
            'ENERGY': '⚡ Energy Systems',
            'WASTE': '♻️ Waste Management',
            'TRANSPORT': '🚗 Transport & Mobility',
            'FOOD': '🌾 Food Systems',
            'BIODIVERSITY': '🦋 Biodiversity',
            'GOVERNANCE': '🏛️ Governance & Policy',
        }
        return domain_display.get(self.iuc_domain, self.iuc_domain)


class Document(models.Model):
    DOC_TYPES = [
        ('FIELD_NOTE', '📝 Field Note'),
        ('DRAFT', '📄 Draft Publication'),
        ('REPORT', '📊 Interim Report'),
    ]
    
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=500)
    document_type = models.CharField(max_length=50, choices=DOC_TYPES, default='FIELD_NOTE')
    file = models.FileField(upload_to='workspace_docs/%Y/%m/')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_documents')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    def get_document_type_display(self):
        return dict(self.DOC_TYPES).get(self.document_type, self.document_type)


# ========== ADD THIS MODEL ==========
class DocumentComment(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Comment by {self.user.username} on {self.document.title}"