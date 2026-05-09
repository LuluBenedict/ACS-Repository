from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Workspace

@login_required
def workspace_list(request):
    workspaces = Workspace.objects.filter(members=request.user)
    return render(request, 'collaboration/workspaces.html', {'workspaces': workspaces})

@login_required
def workspace_detail(request, pk):
    workspace = Workspace.objects.get(pk=pk)
    return render(request, 'collaboration/workspace_detail.html', {'workspace': workspace})