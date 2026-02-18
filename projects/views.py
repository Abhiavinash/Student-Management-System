from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Project, ProjectReview
from .forms import ProjectForm, ProjectReviewForm


def portfolio(request, username):
    """View user's project portfolio"""
    user = get_object_or_404(User, username=username)
    projects = Project.objects.filter(student=user, is_public=True).order_by('-created_at')
    featured = projects.filter(is_featured=True)[:3]
    
    context = {
        'portfolio_user': user,
        'projects': projects,
        'featured': featured,
        'is_own_portfolio': request.user == user,
    }
    return render(request, 'projects/portfolio.html', context)


@login_required
def my_projects(request):
    """View user's own projects"""
    projects = Project.objects.filter(student=request.user).order_by('-created_at')
    
    context = {
        'projects': projects,
    }
    return render(request, 'projects/my_projects.html', context)


@login_required
def create_project(request):
    """Create a new project"""
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.student = request.user
            project.save()
            messages.success(request, 'Project created successfully!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'projects/project_form.html', context)


@login_required
def edit_project(request, pk):
    """Edit a project"""
    project = get_object_or_404(Project, pk=pk)
    
    if project.student != request.user and not request.user.is_staff:
        messages.error(request, 'You cannot edit this project.')
        return redirect('my_projects')
    
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Project updated successfully!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm(instance=project)
    
    context = {'form': form, 'action': 'Edit', 'project': project}
    return render(request, 'projects/project_form.html', context)


@login_required
def delete_project(request, pk):
    """Delete a project"""
    project = get_object_or_404(Project, pk=pk)
    
    if project.student != request.user and not request.user.is_staff:
        messages.error(request, 'You cannot delete this project.')
        return redirect('my_projects')
    
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted successfully!')
        return redirect('my_projects')
    
    context = {'project': project}
    return render(request, 'projects/project_confirm_delete.html', context)


def project_detail(request, pk):
    """View project details"""
    project = get_object_or_404(Project, pk=pk)
    
    if not project.is_public and request.user != project.student and not request.user.is_staff:
        messages.error(request, 'This project is not public.')
        return redirect('course_list')
    
    reviews = project.reviews.all().order_by('-created_at')
    user_review = reviews.filter(reviewer=request.user).first() if request.user.is_authenticated else None
    
    context = {
        'project': project,
        'reviews': reviews,
        'user_review': user_review,
        'can_review': request.user.is_authenticated and request.user != project.student,
    }
    return render(request, 'projects/project_detail.html', context)


@login_required
def add_review(request, pk):
    """Add review to a project"""
    project = get_object_or_404(Project, pk=pk)
    
    if request.user == project.student:
        messages.error(request, 'You cannot review your own project.')
        return redirect('project_detail', pk=pk)
    
    try:
        review = ProjectReview.objects.get(project=project, reviewer=request.user)
        instance = review
    except ProjectReview.DoesNotExist:
        instance = None
    
    if request.method == 'POST':
        form = ProjectReviewForm(request.POST, instance=instance)
        if form.is_valid():
            review = form.save(commit=False)
            review.project = project
            review.reviewer = request.user
            review.save()
            messages.success(request, 'Review submitted successfully!')
            return redirect('project_detail', pk=pk)
    else:
        form = ProjectReviewForm(instance=instance)
    
    context = {'form': form, 'project': project}
    return render(request, 'projects/add_review.html', context)


def projects_showcase(request):
    """View all public projects"""
    projects = Project.objects.filter(is_public=True, status='completed').order_by('-created_at')
    
    # Filter by search
    search_query = request.GET.get('q', '')
    if search_query:
        from django.db.models import Q
        projects = projects.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(technologies__icontains=search_query)
        )
    
    featured = Project.objects.filter(is_public=True, is_featured=True)[:6]
    
    context = {
        'projects': projects,
        'featured': featured,
        'search_query': search_query,
    }
    return render(request, 'projects/showcase.html', context)
