from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Workspace, Document
from django.contrib.auth.models import User
from utils.email_utils import send_invitation_email

@login_required
def workspace_list(request):
    # Get workspaces where user is a member
    workspaces = Workspace.objects.filter(members=request.user)
    return render(request, 'collaboration/workspace_list.html', {'workspaces': workspaces})

@login_required
def create_workspace(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        iuc_domain = request.POST.get('iuc_domain', 'WATER')
        
        if name:
            workspace = Workspace.objects.create(
                name=name,
                description=description,
                iuc_domain=iuc_domain,
                created_by=request.user
            )
            # Add creator as member
            workspace.members.add(request.user)
            messages.success(request, f'Workspace "{name}" created successfully!')
            return redirect('/collaboration/')
        else:
            messages.error(request, 'Workspace name is required')
    
    return redirect('/collaboration/')

@login_required
def workspace_detail(request, pk):
    workspace = get_object_or_404(Workspace, pk=pk)
    
    # Check if user is a member
    if request.user not in workspace.members.all() and request.user != workspace.created_by:
        messages.error(request, 'You do not have access to this workspace')
        return redirect('/collaboration/')
    
    return render(request, 'collaboration/workspace_detail.html', {'workspace': workspace})

@login_required
def upload_document(request, pk):
    workspace = get_object_or_404(Workspace, pk=pk)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        document_type = request.POST.get('document_type')
        file = request.FILES.get('file')
        
        if title and file:
            document = Document.objects.create(
                workspace=workspace,
                title=title,
                document_type=document_type,
                file=file,
                uploaded_by=request.user
            )
            messages.success(request, f'Document "{title}" uploaded successfully!')
        else:
            messages.error(request, 'Please provide title and file')
    
    return redirect(f'/collaboration/{pk}/')

@login_required
def invite_member(request, pk):
    workspace = get_object_or_404(Workspace, pk=pk)
    
    if request.method == 'POST':
        username = request.POST.get('username')
        
        try:
            user = User.objects.get(username=username)
            if user not in workspace.members.all():
                workspace.members.add(user)
                messages.success(request, f'{username} has been added to the workspace!')
            else:
                messages.info(request, f'{username} is already a member')
        except User.DoesNotExist:
            messages.error(request, f'User "{username}" does not exist')
    
    return redirect(f'/collaboration/{pk}/')
# ========== COMMENT FUNCTIONS ==========
@login_required
def add_comment(request, workspace_id, document_id):
    """Add a comment to a document"""
    workspace = get_object_or_404(Workspace, pk=workspace_id)
    document = get_object_or_404(Document, pk=document_id, workspace=workspace)
    
    if request.method == 'POST':
        comment_text = request.POST.get('comment')
        
        if comment_text:
            DocumentComment.objects.create(
                document=document,
                user=request.user,
                comment=comment_text
            )
            messages.success(request, 'Comment added successfully!')
        else:
            messages.error(request, 'Comment cannot be empty')
    
    return redirect(f'/collaboration/{workspace_id}/')


@login_required
def delete_comment(request, workspace_id, document_id, comment_id):
    """Delete a comment"""
    comment = get_object_or_404(DocumentComment, pk=comment_id)
    
    # Only the comment owner or workspace owner can delete
    if comment.user == request.user or comment.document.workspace.created_by == request.user:
        comment.delete()
        messages.success(request, 'Comment deleted successfully!')
    else:
        messages.error(request, 'You do not have permission to delete this comment')
    
    return redirect(f'/collaboration/{workspace_id}/')