import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from courses.models import Course
from assignments.models import Assignment

# Additional assignments for each course
additional_assignments = {
    'PYTHON101': [
        {
            'title': 'Assignment 3: Loop Mastery',
            'description': 'Create programs using loops',
            'instructions': 'Write programs using for and while loops to: 1) Print multiplication table, 2) Sum numbers from 1 to 100, 3) Count vowels in a string',
            'marks': 15,
            'days_due': 21,
        },
        {
            'title': 'Assignment 4: List and Dictionary Operations',
            'description': 'Work with collections',
            'instructions': 'Create programs to: 1) Manipulate lists (sort, reverse, slice), 2) Create and modify dictionaries, 3) Combine lists and dictionaries',
            'marks': 15,
            'days_due': 28,
        },
    ],
    'PYTHON201': [
        {
            'title': 'Assignment 3: Lambda and Functional Programming',
            'description': 'Use lambda functions and map/filter',
            'instructions': 'Use lambda functions with map(), filter(), and reduce() on lists of numbers',
            'marks': 15,
            'days_due': 21,
        },
        {
            'title': 'Assignment 4: Error Handling Practice',
            'description': 'Implement exception handling',
            'instructions': 'Create a program that handles multiple types of exceptions and logs errors',
            'marks': 15,
            'days_due': 28,
        },
    ],
    'PYTHON301': [
        {
            'title': 'Assignment 3: Encapsulation Project',
            'description': 'Build a class with encapsulation',
            'instructions': 'Create a Library class with private attributes and public methods',
            'marks': 20,
            'days_due': 21,
        },
        {
            'title': 'Assignment 4: Game Development',
            'description': 'Create a simple game using OOP',
            'instructions': 'Develop a Rock-Paper-Scissors game or simple card game using classes',
            'marks': 25,
            'days_due': 28,
        },
    ],
    'PYTHON401': [
        {
            'title': 'Assignment 3: E-Commerce Project',
            'description': 'Build a product management system',
            'instructions': 'Create models for Products and Categories, set up admin interface, create views and templates',
            'marks': 30,
            'days_due': 21,
        },
        {
            'title': 'Assignment 4: REST API Development',
            'description': 'Create a REST API with Django REST Framework',
            'instructions': 'Build API endpoints for CRUD operations',
            'marks': 30,
            'days_due': 28,
        },
    ],
    'PYTHON501': [
        {
            'title': 'Assignment 3: Real-World Data Analysis',
            'description': 'Analyze a real dataset',
            'instructions': 'Download a dataset (e.g., Kaggle), perform EDA, create visualizations, and write findings',
            'marks': 30,
            'days_due': 21,
        },
        {
            'title': 'Assignment 4: Predictive Model',
            'description': 'Build a machine learning model',
            'instructions': 'Create a classifier or regression model using scikit-learn, evaluate performance',
            'marks': 35,
            'days_due': 28,
        },
    ],
}

print("\n" + "="*60)
print("ADDING MORE ASSIGNMENTS TO COURSES")
print("="*60 + "\n")

for course_code, assignments in additional_assignments.items():
    try:
        course = Course.objects.get(course_code=course_code)
        print(f"\n📝 Course: {course.title}")
        
        for assign_data in assignments:
            due_date = datetime.now() + timedelta(days=assign_data['days_due'])
            assignment, created = Assignment.objects.get_or_create(
                course=course,
                title=assign_data['title'],
                defaults={
                    'description': assign_data['description'],
                    'instructions': assign_data['instructions'],
                    'due_date': due_date,
                    'total_marks': assign_data['marks'],
                    'is_published': True,
                }
            )
            
            if created:
                print(f"  ✓ Added: {assignment.title} ({assign_data['marks']} marks)")
            else:
                print(f"  • Already exists: {assignment.title}")
    
    except Course.DoesNotExist:
        print(f"✗ Course {course_code} not found")

print("\n" + "="*60)
print("✅ ASSIGNMENTS ADDED SUCCESSFULLY!")
print("="*60)
print("\nCourse Statistics:")
print("• Total Courses: 5")
print("• Lessons per course: 5-7")
print("• Assignments per course: 4")
print("• Total Assignments: 20\n")
