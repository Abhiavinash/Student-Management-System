from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Student
from .forms import StudentForm

def student_list(request):
    """Display list of all students with search functionality"""
    query = request.GET.get('q', '')
    
    if query:
        students = Student.objects.filter(
            Q(name__icontains=query) | Q(email__icontains=query)
        )
    else:
        students = Student.objects.all()
    
    context = {
        'students': students,
        'query': query,
    }
    return render(request, 'students/student_list.html', context)

def student_detail(request, pk):
    """Display details of a specific student"""
    student = get_object_or_404(Student, pk=pk)
    context = {'student': student}
    return render(request, 'students/student_detail.html', context)

def student_create(request):
    """Create a new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    
    context = {'form': form, 'action': 'Add'}
    return render(request, 'students/student_form.html', context)

def student_update(request, pk):
    """Update an existing student"""
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_detail', pk=pk)
    else:
        form = StudentForm(instance=student)
    
    context = {'form': form, 'action': 'Update', 'student': student}
    return render(request, 'students/student_form.html', context)

def student_delete(request, pk):
    """Delete a student"""
    student = get_object_or_404(Student, pk=pk)
    
    if request.method == 'POST':
        name = student.name
        student.delete()
        messages.success(request, f'Student {name} deleted successfully!')
        return redirect('student_list')
    
    context = {'student': student}
    return render(request, 'students/student_confirm_delete.html', context)

def top_students(request):
    """Display top students by GPA"""
    try:
        min_gpa = float(request.GET.get('min_gpa', 3.0))
    except (ValueError, TypeError):
        min_gpa = 3.0
    
    students = Student.objects.filter(gpa__gte=min_gpa).order_by('-gpa')
    
    context = {
        'students': students,
        'min_gpa': min_gpa,
    }
    return render(request, 'students/top_students.html', context)
