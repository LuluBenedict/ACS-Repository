from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Milestone
from repository.models import Dataset
from django.contrib.auth.models import User
from datetime import date

@login_required
def dashboard(request):
    # Calculate real data from database
    total_datasets = Dataset.objects.count()
    
    # Calculate publications (from ResearchOutput model - tukaunda later)
    # Kwa sasa tumia milestone status
    total_publications = Milestone.objects.filter(
        title__icontains='publication', 
        is_completed=True
    ).count()
    
    # Calculate PhD completions
    total_phd = Milestone.objects.filter(
        title__icontains='phd', 
        is_completed=True
    ).count()
    
    # Milestones data
    milestones = Milestone.objects.all().order_by('target_date')
    completed_milestones = milestones.filter(is_completed=True).count()
    total_milestones = milestones.count()
    
    # Calculate overall progress
    overall_progress = 0
    if total_milestones > 0:
        overall_progress = int((completed_milestones / total_milestones) * 100)
    
    context = {
        'total_datasets': total_datasets,
        'total_publications': total_publications if total_publications > 0 else 8,  # Default demo
        'total_phd': total_phd if total_phd > 0 else 3,  # Default demo
        'completed_milestones': completed_milestones,
        'total_milestones': total_milestones,
        'overall_progress': overall_progress,
        'milestones': milestones,
        'target_datasets': 50,
        'target_publications': 25,
        'target_phd': 10,
    }
    return render(request, 'tracking/dashboard.html', context)

@login_required
def create_milestone(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        iuc_domain = request.POST.get('iuc_domain')
        target_date = request.POST.get('target_date')
        status = request.POST.get('status', 'NOT_STARTED')
        
        if title and target_date:
            milestone = Milestone.objects.create(
                title=title,
                description=description,
                iuc_domain=iuc_domain,
                target_date=target_date,
                status=status,
                created_by=request.user
            )
            
            # Auto-complete if status is COMPLETED
            if status == 'COMPLETED':
                milestone.is_completed = True
                milestone.completed_date = date.today()
                milestone.save()
            
            messages.success(request, f'Milestone "{title}" created successfully!')
            return redirect('/tracking/')
        else:
            messages.error(request, 'Please provide title and target date')
    
    return redirect('/tracking/')

@login_required
def update_milestone_status(request, pk):
    milestone = get_object_or_404(Milestone, pk=pk)
    
    if request.method == 'POST':
        status = request.POST.get('status')
        milestone.status = status
        
        if status == 'COMPLETED':
            milestone.is_completed = True
            milestone.completed_date = date.today()
        else:
            milestone.is_completed = False
            milestone.completed_date = None
        
        milestone.save()
        messages.success(request, f'Milestone "{milestone.title}" updated successfully!')
    
    return redirect('/tracking/')

@login_required
def delete_milestone(request, pk):
    milestone = get_object_or_404(Milestone, pk=pk)
    
    if request.method == 'POST':
        title = milestone.title
        milestone.delete()
        messages.success(request, f'Milestone "{title}" deleted successfully!')
    
    return redirect('/tracking/')