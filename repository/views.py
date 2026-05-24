from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Dataset

@login_required
def list_datasets(request):
    """Display all datasets with search filters"""
    datasets = Dataset.objects.all().order_by('-created_at')
    
    # Get filter parameters
    search_query = request.GET.get('search', '')
    domain_filter = request.GET.get('domain', '')
    sort_by = request.GET.get('sort', '-created_at')
    
    # Apply search filter
    if search_query:
        datasets = datasets.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(keywords__icontains=search_query)
        )
    
    # Apply domain filter
    if domain_filter and domain_filter != 'all':
        datasets = datasets.filter(domain=domain_filter)
    
    # Apply sorting
    if sort_by == 'title':
        datasets = datasets.order_by('title')
    elif sort_by == '-title':
        datasets = datasets.order_by('-title')
    elif sort_by == 'downloads':
        datasets = datasets.order_by('-downloads')
    elif sort_by == '-created_at':
        datasets = datasets.order_by('-created_at')
    elif sort_by == 'created_at':
        datasets = datasets.order_by('created_at')
    
  
    # Hardcoded domains (safe option)
    domains = [
        ('WATER', 'Urban Water Management'),
        ('ENERGY', 'Energy Systems'),
        ('WASTE', 'Waste Management'),
        ('TRANSPORT', 'Transport & Mobility'),
        ('FOOD', 'Food Systems'),
        ('BIODIVERSITY', 'Biodiversity'),
        ('GOVERNANCE', 'Governance & Policy'),
    ]
    
    context = {
        'datasets': datasets,
        'search_query': search_query,
        'domain_filter': domain_filter,
        'sort_by': sort_by,
        'domains': domains,  # Tumia hii badala ya Dataset.DOMAIN_CHOICES
    }
    return render(request, 'repository/dataset_list.html', context)
@login_required
def upload_dataset(request):
    """Upload a new dataset"""
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        domain = request.POST.get('domain', 'WATER')
        keywords = request.POST.get('keywords', '')
        file = request.FILES.get('file')
        
        if title and file:
            dataset = Dataset.objects.create(
                title=title,
                description=description,
                domain=domain,
                keywords=keywords,
                file=file,
                uploaded_by=request.user
            )
            messages.success(request, f'Dataset "{title}" uploaded successfully!')
            return redirect('/repository/')
        else:
            messages.error(request, 'Please provide title and file')
    
    return render(request, 'repository/dataset_upload.html')

@login_required
def dataset_detail(request, pk):
    """Display dataset details"""
    dataset = get_object_or_404(Dataset, pk=pk)
    return render(request, 'repository/dataset_detail.html', {'dataset': dataset})

@login_required
def download_dataset(request, pk):
    """Download dataset file"""
    dataset = get_object_or_404(Dataset, pk=pk)
    # Increment download count
    dataset.downloads += 1
    dataset.save()
    return redirect(dataset.file.url)