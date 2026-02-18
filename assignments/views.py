from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from courses.models import Course, Enrollment
from .models import Assignment, Submission
from .forms import AssignmentForm, SubmissionForm, GradeForm


@login_required
def assignment_list(request, course_pk):
    """View all assignments for a course"""
    course = get_object_or_404(Course, pk=course_pk)
    assignments = course.assignments.filter(is_published=True)
    
    # Check if student is enrolled
    is_instructor = course.instructor == request.user
    is_enrolled = Enrollment.objects.filter(course=course, student=request.user).exists()
    
    if not (is_instructor or is_enrolled or request.user.is_staff):
        messages.error(request, 'You are not enrolled in this course.')
        return redirect('course_detail', pk=course_pk)
    
    context = {
        'course': course,
        'assignments': assignments,
        'is_instructor': is_instructor,
    }
    return render(request, 'assignments/assignment_list.html', context)


@login_required
def assignment_detail(request, pk):
    """View assignment details"""
    assignment = get_object_or_404(Assignment, pk=pk)
    course = assignment.course
    
    # Check authorization
    is_instructor = course.instructor == request.user
    is_enrolled = Enrollment.objects.filter(course=course, student=request.user).exists()
    
    if not (is_instructor or is_enrolled or request.user.is_staff):
        messages.error(request, 'You are not enrolled in this course.')
        return redirect('course_list')
    
    # Get submission if exists
    submission = Submission.objects.filter(assignment=assignment, student=request.user).first()
    submissions = assignment.submissions.all() if is_instructor else None
    
    context = {
        'assignment': assignment,
        'course': course,
        'submission': submission,
        'submissions': submissions,
        'is_instructor': is_instructor,
        'is_past_due': timezone.now() > assignment.due_date,
    }
    return render(request, 'assignments/assignment_detail.html', context)


@login_required
def submit_assignment(request, pk):
    """Submit assignment"""
    assignment = get_object_or_404(Assignment, pk=pk)
    course = assignment.course
    
    # Check if enrolled
    if not (Enrollment.objects.filter(course=course, student=request.user).exists() or 
            request.user.is_staff):
        messages.error(request, 'You are not enrolled in this course.')
        return redirect('course_list')
    
    # Check if already submitted
    existing_submission = Submission.objects.filter(assignment=assignment, student=request.user).first()
    
    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES, instance=existing_submission)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignment
            submission.student = request.user
            
            # Check if late
            if timezone.now() > assignment.due_date:
                submission.status = 'late'
            else:
                submission.status = 'submitted'
            
            submission.save()
            messages.success(request, 'Assignment submitted successfully!')
            return redirect('assignment_detail', pk=pk)
    else:
        form = SubmissionForm(instance=existing_submission)
    
    context = {
        'assignment': assignment,
        'form': form,
        'existing_submission': existing_submission,
    }
    return render(request, 'assignments/submit_assignment.html', context)


@login_required
def create_assignment(request, course_pk):
    """Create assignment (instructor only)"""
    course = get_object_or_404(Course, pk=course_pk)
    
    if course.instructor != request.user and not request.user.is_staff:
        messages.error(request, 'You cannot create assignments for this course.')
        return redirect('course_detail', pk=course_pk)
    
    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.course = course
            assignment.save()
            messages.success(request, 'Assignment created successfully!')
            return redirect('assignment_detail', pk=assignment.pk)
    else:
        form = AssignmentForm()
    
    context = {'form': form, 'course': course, 'action': 'Create'}
    return render(request, 'assignments/assignment_form.html', context)


@login_required
def grade_submission(request, pk):
    """Grade student submission (instructor only)"""
    submission = get_object_or_404(Submission, pk=pk)
    assignment = submission.assignment
    course = assignment.course
    
    if course.instructor != request.user and not request.user.is_staff:
        messages.error(request, 'You cannot grade this submission.')
        return redirect('assignment_detail', pk=assignment.pk)
    
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=submission)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.status = 'graded'
            submission.save()
            messages.success(request, 'Submission graded successfully!')
            return redirect('assignment_detail', pk=assignment.pk)
    else:
        form = GradeForm(instance=submission)
    
    context = {
        'form': form,
        'submission': submission,
        'assignment': assignment,
    }
    return render(request, 'assignments/grade_submission.html', context)


@login_required
def my_assignments(request):
    """View student's assignments and submissions"""
    # Get all courses student is enrolled in
    enrollments = Enrollment.objects.filter(student=request.user).values_list('course', flat=True)
    assignments = Assignment.objects.filter(course__id__in=enrollments)
    
    # Get submissions
    submissions = Submission.objects.filter(student=request.user)
    
    # Group by status
    pending = assignments.exclude(id__in=submissions.values_list('assignment', flat=True))
    
    context = {
        'assignments': assignments,
        'submissions': submissions,
        'pending': pending,
    }
    return render(request, 'assignments/my_assignments.html', context)
