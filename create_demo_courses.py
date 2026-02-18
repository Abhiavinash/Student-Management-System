import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from django.contrib.auth.models import User
from courses.models import Course, Lesson, Enrollment
from assignments.models import Assignment
from projects.models import Project

# Get instructor and student
instructor = User.objects.get(username='instructor')
student = User.objects.get(username='student')

# Define 5 Python courses
courses_data = [
    {
        'title': 'Python Basics for Beginners',
        'code': 'PYTHON101',
        'description': 'Learn the fundamentals of Python programming. This course covers variables, data types, control flow, and basic functions.',
        'level': 'beginner',
        'category': 'Python',
        'duration': 4,
        'start': datetime.now().date(),
        'end': (datetime.now() + timedelta(days=28)).date(),
        'lessons': [
            {
                'title': 'Introduction to Python',
                'description': 'Get started with Python',
                'content': '<h3>What is Python?</h3><p>Python is a high-level, interpreted programming language known for its simplicity and readability. It is widely used for web development, data science, artificial intelligence, and more.</p><h3>Key Features:</h3><ul><li>Easy to learn and read</li><li>Powerful standard library</li><li>Large community</li><li>Versatile applications</li></ul>',
                'order': 1,
            },
            {
                'title': 'Variables and Data Types',
                'description': 'Understanding variables and basic data types',
                'content': '<h3>Variables</h3><p>Variables are containers for storing data values. In Python, you do not need to declare the type of a variable.</p><h3>Data Types</h3><ul><li>String: "Hello"</li><li>Integer: 42</li><li>Float: 3.14</li><li>Boolean: True/False</li><li>List: [1, 2, 3]</li></ul>',
                'order': 2,
            },
            {
                'title': 'Control Flow: If-Else',
                'description': 'Learn conditional statements',
                'content': '<h3>If-Else Statements</h3><p>Use if-else statements to execute code based on conditions.</p><pre>if x > 5:\n    print("x is greater than 5")\nelse:\n    print("x is not greater than 5")</pre>',
                'order': 3,
            },
        ],
        'assignments': [
            {
                'title': 'Assignment 1: Python Setup and Hello World',
                'description': 'Set up Python and create your first program',
                'instructions': 'Install Python 3.x, set up an IDE or text editor, and write a program that prints "Hello, World!"',
                'marks': 10,
                'days_due': 7,
            },
            {
                'title': 'Assignment 2: Working with Variables',
                'description': 'Create programs using variables and data types',
                'instructions': 'Write a Python program that: 1) Declares variables of different types, 2) Performs operations on them, 3) Prints the results',
                'marks': 15,
                'days_due': 14,
            },
        ]
    },
    {
        'title': 'Functions and Modules in Python',
        'code': 'PYTHON201',
        'description': 'Master functions, parameters, return values, and Python modules. Learn how to write reusable and modular code.',
        'level': 'intermediate',
        'category': 'Python',
        'duration': 4,
        'start': datetime.now().date(),
        'end': (datetime.now() + timedelta(days=28)).date(),
        'lessons': [
            {
                'title': 'Introduction to Functions',
                'description': 'Learn the basics of functions',
                'content': '<h3>What is a Function?</h3><p>A function is a reusable block of code that performs a specific task.</p><h3>Function Syntax</h3><pre>def greet(name):\n    print(f"Hello, {name}!")\n\ngreet("Alice")</pre>',
                'order': 1,
            },
            {
                'title': 'Parameters and Return Values',
                'description': 'Understanding function parameters and return values',
                'content': '<h3>Parameters</h3><p>Parameters allow you to pass data to functions.</p><h3>Return Values</h3><pre>def add(a, b):\n    return a + b\n\nresult = add(5, 3)\nprint(result)  # Output: 8</pre>',
                'order': 2,
            },
            {
                'title': 'Python Modules',
                'description': 'Using built-in and custom modules',
                'content': '<h3>Built-in Modules</h3><p>Python comes with many useful modules like math, random, and datetime.</p><pre>import math\nprint(math.sqrt(16))  # Output: 4.0</pre>',
                'order': 3,
            },
        ],
        'assignments': [
            {
                'title': 'Assignment 1: Create Custom Functions',
                'description': 'Write multiple custom functions',
                'instructions': 'Create functions for: 1) Calculate factorial, 2) Check if a number is prime, 3) Find the largest number in a list',
                'marks': 20,
                'days_due': 7,
            },
            {
                'title': 'Assignment 2: Module Exploration',
                'description': 'Use Python built-in modules',
                'instructions': 'Write programs using at least 3 different modules (math, random, datetime, etc.)',
                'marks': 15,
                'days_due': 14,
            },
        ]
    },
    {
        'title': 'Object-Oriented Programming in Python',
        'code': 'PYTHON301',
        'description': 'Learn OOP fundamentals including classes, objects, inheritance, and polymorphism. Build robust and scalable applications.',
        'level': 'intermediate',
        'category': 'Python',
        'duration': 5,
        'start': datetime.now().date(),
        'end': (datetime.now() + timedelta(days=35)).date(),
        'lessons': [
            {
                'title': 'Classes and Objects',
                'description': 'Understanding classes and object creation',
                'content': '<h3>What is a Class?</h3><p>A class is a blueprint for creating objects.</p><pre>class Dog:\n    def __init__(self, name):\n        self.name = name\n\n    def bark(self):\n        print(f"{self.name} is barking!")\n\nmy_dog = Dog("Buddy")\nmy_dog.bark()</pre>',
                'order': 1,
            },
            {
                'title': 'Inheritance',
                'description': 'Learn about class inheritance',
                'content': '<h3>Inheritance</h3><p>Inheritance allows a class to inherit properties and methods from another class.</p><pre>class Animal:\n    def sound(self):\n        pass\n\nclass Cat(Animal):\n    def sound(self):\n        print("Meow")</pre>',
                'order': 2,
            },
            {
                'title': 'Polymorphism',
                'description': 'Understanding polymorphism in OOP',
                'content': '<h3>Polymorphism</h3><p>Polymorphism allows objects of different types to be treated as objects of a common parent type.</p>',
                'order': 3,
            },
        ],
        'assignments': [
            {
                'title': 'Assignment 1: Design a Class Hierarchy',
                'description': 'Create a class hierarchy with inheritance',
                'instructions': 'Design classes for: 1) Vehicle (base), 2) Car and Motorcycle (derived), 3) Implement methods and test',
                'marks': 25,
                'days_due': 7,
            },
            {
                'title': 'Assignment 2: Banking System',
                'description': 'Build a simple banking system using OOP',
                'instructions': 'Create Account class with deposit, withdraw, and balance methods',
                'marks': 25,
                'days_due': 14,
            },
        ]
    },
    {
        'title': 'Web Development with Django',
        'code': 'PYTHON401',
        'description': 'Build dynamic web applications using Django framework. Learn models, views, templates, and deployment.',
        'level': 'advanced',
        'category': 'Python',
        'duration': 6,
        'start': datetime.now().date(),
        'end': (datetime.now() + timedelta(days=42)).date(),
        'lessons': [
            {
                'title': 'Django Basics',
                'description': 'Introduction to Django framework',
                'content': '<h3>What is Django?</h3><p>Django is a high-level Python web framework that encourages rapid development and clean design.</p><h3>MVT Architecture</h3><ul><li>Model: Database layer</li><li>View: Business logic</li><li>Template: Presentation layer</li></ul>',
                'order': 1,
            },
            {
                'title': 'Models and Databases',
                'description': 'Creating models and working with databases',
                'content': '<h3>Django Models</h3><p>Models define the structure of your data.</p><pre>class Article(models.Model):\n    title = models.CharField(max_length=200)\n    content = models.TextField()\n    published = models.DateTimeField(auto_now_add=True)</pre>',
                'order': 2,
            },
            {
                'title': 'Views and Templates',
                'description': 'Building views and templates',
                'content': '<h3>Views</h3><p>Views process requests and return responses.</p><h3>Templates</h3><p>Templates render HTML with dynamic data.</p>',
                'order': 3,
            },
        ],
        'assignments': [
            {
                'title': 'Assignment 1: Blog Application',
                'description': 'Create a simple blog with Django',
                'instructions': 'Build a blog with: 1) Post model, 2) List and detail views, 3) Template rendering',
                'marks': 30,
                'days_due': 7,
            },
            {
                'title': 'Assignment 2: Todo List App',
                'description': 'Build a todo list application',
                'instructions': 'Create CRUD operations for tasks with Django',
                'marks': 30,
                'days_due': 14,
            },
        ]
    },
    {
        'title': 'Data Science with Python',
        'code': 'PYTHON501',
        'description': 'Learn data analysis and visualization using NumPy, Pandas, and Matplotlib. Apply Python to real-world data science problems.',
        'level': 'advanced',
        'category': 'Python',
        'duration': 5,
        'start': datetime.now().date(),
        'end': (datetime.now() + timedelta(days=35)).date(),
        'lessons': [
            {
                'title': 'Introduction to NumPy',
                'description': 'Learn NumPy for numerical computing',
                'content': '<h3>NumPy Arrays</h3><p>NumPy provides fast and efficient arrays for numerical operations.</p><pre>import numpy as np\narr = np.array([1, 2, 3, 4, 5])\nprint(np.mean(arr))</pre>',
                'order': 1,
            },
            {
                'title': 'Data Analysis with Pandas',
                'description': 'Master Pandas for data manipulation',
                'content': '<h3>DataFrames</h3><p>Pandas DataFrames are two-dimensional labeled data structures.</p><pre>import pandas as pd\ndf = pd.read_csv("data.csv")\nprint(df.head())</pre>',
                'order': 2,
            },
            {
                'title': 'Data Visualization',
                'description': 'Create visualizations with Matplotlib',
                'content': '<h3>Data Visualization</h3><p>Matplotlib helps you create charts and graphs.</p>',
                'order': 3,
            },
        ],
        'assignments': [
            {
                'title': 'Assignment 1: Data Analysis Project',
                'description': 'Analyze a dataset using Pandas',
                'instructions': 'Load CSV data, perform analysis, and create visualizations',
                'marks': 25,
                'days_due': 7,
            },
            {
                'title': 'Assignment 2: Statistical Analysis',
                'description': 'Apply statistical methods to data',
                'instructions': 'Calculate statistics, create distributions, and interpret results',
                'marks': 25,
                'days_due': 14,
            },
        ]
    },
]

print("\n" + "="*60)
print("CREATING 5 PYTHON COURSES WITH ASSIGNMENTS")
print("="*60 + "\n")

for course_data in courses_data:
    # Create course
    course, created = Course.objects.get_or_create(
        course_code=course_data['code'],
        defaults={
            'title': course_data['title'],
            'description': course_data['description'],
            'instructor': instructor,
            'level': course_data['level'],
            'category': course_data['category'],
            'duration_weeks': course_data['duration'],
            'start_date': course_data['start'],
            'end_date': course_data['end'],
            'capacity': 50,
            'is_active': True,
        }
    )
    
    if created:
        print(f"✓ Created Course: {course.title} ({course.course_code})")
    else:
        print(f"• Course already exists: {course.title}")
    
    # Add lessons
    for lesson_data in course_data['lessons']:
        lesson, _ = Lesson.objects.get_or_create(
            course=course,
            title=lesson_data['title'],
            defaults={
                'description': lesson_data['description'],
                'content': lesson_data['content'],
                'order': lesson_data['order'],
                'is_published': True,
            }
        )
        print(f"  └─ ✓ Lesson: {lesson.title}")
    
    # Add assignments
    for assign_data in course_data['assignments']:
        due_date = datetime.now() + timedelta(days=assign_data['days_due'])
        assignment, _ = Assignment.objects.get_or_create(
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
        print(f"  └─ ✓ Assignment: {assignment.title}")
    
    # Enroll student
    enrollment, _ = Enrollment.objects.get_or_create(
        course=course,
        student=student,
        defaults={'status': 'active'}
    )
    
    print()

print("="*60)
print("✅ SETUP COMPLETE!")
print("="*60)
print("\nNow you can:")
print("1. Login as 'student' with password 'student123'")
print("2. Go to 'My Courses' to see all 5 enrolled courses")
print("3. Click on a course to view lessons and assignments")
print("4. Submit assignments and get graded\n")
