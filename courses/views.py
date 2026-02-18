from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Course, Enrollment, Lesson
from .forms import CourseForm, LessonForm
from accounts.models import UserProfile


def course_list(request):
    """List all available courses"""
    courses = Course.objects.filter(is_active=True)
    
    # Filter by search
    search_query = request.GET.get('q', '')
    if search_query:
        courses = courses.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(course_code__icontains=search_query)
        )
    
    # Filter by level
    level = request.GET.get('level', '')
    if level:
        courses = courses.filter(level=level)
    
    # Filter by category
    category = request.GET.get('category', '')
    if category:
        courses = courses.filter(category=category)
    
    context = {
        'courses': courses,
        'search_query': search_query,
        'level': level,
        'category': category,
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, pk):
    """View course details"""
    course = get_object_or_404(Course, pk=pk)
    lessons = course.lessons.filter(is_published=True).order_by('order')
    enrollments = course.enrollments.count()
    is_enrolled = False
    
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(course=course, student=request.user).exists()
    
    # Calculate capacity percentage
    capacity_percentage = 0
    if course.capacity > 0:
        capacity_percentage = min(100, int((enrollments / course.capacity) * 100))
    
    context = {
        'course': course,
        'lessons': lessons,
        'enrollments': enrollments,
        'capacity_percentage': capacity_percentage,
        'is_enrolled': is_enrolled,
    }
    return render(request, 'courses/course_detail.html', context)


@login_required
def enroll_course(request, pk):
    """Enroll student in a course"""
    course = get_object_or_404(Course, pk=pk)
    profile = UserProfile.objects.get(user=request.user)
    
    # Check if already enrolled
    if Enrollment.objects.filter(course=course, student=request.user).exists():
        messages.warning(request, 'You are already enrolled in this course.')
        return redirect('course_detail', pk=pk)
    
    # Check if course is full
    if course.enrollment_count() >= course.capacity:
        messages.error(request, 'Course is full. Cannot enroll.')
        return redirect('course_detail', pk=pk)
    
    # Enroll student
    Enrollment.objects.create(course=course, student=request.user)
    messages.success(request, f'Successfully enrolled in {course.title}!')
    return redirect('course_detail', pk=pk)


@login_required
def my_courses(request):
    """View student's enrolled courses"""
    enrollments = Enrollment.objects.filter(student=request.user).select_related('course')
    
    context = {
        'enrollments': enrollments,
    }
    return render(request, 'courses/my_courses.html', context)


@login_required
def view_lesson(request, course_pk, lesson_pk):
    """View lesson content"""
    course = get_object_or_404(Course, pk=course_pk)
    lesson = get_object_or_404(Lesson, pk=lesson_pk, course=course)
    
    # Check if student is enrolled
    if not (request.user == course.instructor or
            Enrollment.objects.filter(course=course, student=request.user).exists() or
            request.user.is_staff):
        messages.error(request, 'You are not enrolled in this course.')
        return redirect('course_detail', pk=course_pk)
    
    # Get adjacent lessons
    lessons = course.lessons.filter(is_published=True).order_by('order')
    lesson_list = list(lessons)
    current_index = lesson_list.index(lesson) if lesson in lesson_list else -1
    
    previous_lesson = lesson_list[current_index - 1] if current_index > 0 else None
    next_lesson = lesson_list[current_index + 1] if current_index < len(lesson_list) - 1 else None
    
    context = {
        'course': course,
        'lesson': lesson,
        'previous_lesson': previous_lesson,
        'next_lesson': next_lesson,
    }
    return render(request, 'courses/lesson_detail.html', context)


@login_required
def instructor_courses(request):
    """View instructor's courses"""
    profile = UserProfile.objects.filter(user=request.user).first()
    
    if not profile or profile.role != 'instructor':
        messages.error(request, 'You must be an instructor to access this page.')
        return redirect('home')
    
    courses = Course.objects.filter(instructor=request.user)
    
    context = {
        'courses': courses,
    }
    return render(request, 'courses/instructor_courses.html', context)


@login_required
def create_course(request):
    """Create new course (instructor only)"""
    profile = UserProfile.objects.filter(user=request.user).first()
    
    if not profile or profile.role != 'instructor':
        messages.error(request, 'You must be an instructor to create courses.')
        return redirect('home')
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, 'Course created successfully!')
            return redirect('course_detail', pk=course.pk)
    else:
        form = CourseForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'courses/course_form.html', context)


@login_required
def edit_course(request, pk):
    """Edit course (instructor only)"""
    course = get_object_or_404(Course, pk=pk)
    
    if course.instructor != request.user and not request.user.is_staff:
        messages.error(request, 'You cannot edit this course.')
        return redirect('course_detail', pk=pk)
    
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('course_detail', pk=course.pk)
    else:
        form = CourseForm(instance=course)
    
    context = {'form': form, 'action': 'Edit', 'course': course}
    return render(request, 'courses/course_form.html', context)


@login_required
def add_lesson(request, course_pk):
    """Add lesson to course"""
    course = get_object_or_404(Course, pk=course_pk)
    
    if course.instructor != request.user and not request.user.is_staff:
        messages.error(request, 'You cannot add lessons to this course.')
        return redirect('course_detail', pk=course_pk)
    
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()
            messages.success(request, 'Lesson added successfully!')
            return redirect('course_detail', pk=course_pk)
    else:
        form = LessonForm()
    
    context = {'form': form, 'course': course, 'action': 'Add'}
    return render(request, 'courses/lesson_form.html', context)
