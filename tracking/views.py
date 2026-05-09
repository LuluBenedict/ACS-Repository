from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Milestone
from repository.models import Dataset

@login_required
def dashboard(request):
    context = {
        'total_outputs': Dataset.objects.count(),
        'completed_milestones': Milestone.objects.filter(is_completed=True).count(),
        'milestones': Milestone.objects.all(),
    }
    return render(request, 'tracking/dashboard.html', context)