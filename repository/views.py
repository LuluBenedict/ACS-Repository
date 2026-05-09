from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Dataset

@login_required
def dataset_list(request):
    datasets = Dataset.objects.all().order_by('-created_at')
    return render(request, 'repository/dataset_list.html', {'datasets': datasets})

@login_required
def dataset_upload(request):
    if request.method == 'POST':
        dataset = Dataset(
            title=request.POST['title'],
            description=request.POST['description'],
            domain=request.POST['domain'],
            keywords=request.POST.get('keywords', ''),
            file=request.FILES['file'],
            uploaded_by=request.user
        )
        dataset.save()
        messages.success(request, 'Dataset uploaded successfully!')
        return redirect('/repository/')
    
    return render(request, 'repository/dataset_upload.html')

@login_required
def dataset_detail(request, pk):
    dataset = get_object_or_404(Dataset, pk=pk)
    return render(request, 'repository/dataset_detail.html', {'dataset': dataset})