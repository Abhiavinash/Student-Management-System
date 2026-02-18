from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.contrib.auth.models import User
from .models import UserProfile
from .forms import CustomUserCreationForm, CustomAuthenticationForm, UserProfileForm


def home(request):
    """Home page view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'accounts/home.html')


@require_http_methods(["GET", "POST"])
def register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/register.html', context)


@require_http_methods(["GET", "POST"])
def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            # Try login with username first, then email
            user = authenticate(username=username, password=password)
            if user is None:
                # Try with email as username
                try:
                    user_obj = User.objects.get(email=username)
                    user = authenticate(username=user_obj.username, password=password)
                except User.DoesNotExist:
                    pass
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid email/username or password.')
    else:
        form = CustomAuthenticationForm()
    
    context = {'form': form}
    return render(request, 'accounts/login.html', context)


@login_required
def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def profile(request):
    """User profile view"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            # Update user first and last name if provided
            if request.POST.get('first_name'):
                request.user.first_name = request.POST.get('first_name')
            if request.POST.get('last_name'):
                request.user.last_name = request.POST.get('last_name')
            if request.POST.get('email'):
                request.user.email = request.POST.get('email')
            request.user.save()
            
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        initial_data = {
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
        }
        form = UserProfileForm(instance=profile, initial=initial_data)
    
    context = {
        'profile': profile,
        'form': form,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def dashboard(request):
    """Dashboard view"""
    profile = UserProfile.objects.filter(user=request.user).first()
    
    # Get courses and assignments counts
    from courses.models import Course, Enrollment
    from assignments.models import Assignment, Submission
    
    if profile and profile.role == 'student':
        courses = Enrollment.objects.filter(student=request.user).values_list('course', flat=True)
        enrollments = Enrollment.objects.filter(student=request.user)
        assignments = Assignment.objects.filter(course__id__in=courses)
        submissions = Submission.objects.filter(student=request.user)
        pending_assignments = assignments.exclude(id__in=submissions.values_list('assignment', flat=True))
        
        context = {
            'enrollments': enrollments.count(),
            'assignments': assignments.count(),
            'submissions': submissions.count(),
            'pending': pending_assignments.count(),
            'recent_courses': enrollments[:5],
            'recent_submissions': submissions[:5],
        }
    else:
        # Instructor/Admin dashboard
        courses = Course.objects.filter(instructor=request.user)
        enrollments = Enrollment.objects.filter(course__in=courses)
        assignments = Assignment.objects.filter(course__in=courses)
        
        context = {
            'courses': courses.count(),
            'enrollments': enrollments.count(),
            'assignments': assignments.count(),
            'recent_courses': courses[:5],
        }
    
    return render(request, 'accounts/dashboard.html', context)
