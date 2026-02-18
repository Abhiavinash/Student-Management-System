import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from courses.models import Course, Lesson
from datetime import datetime, timedelta

# Define additional detailed lessons for each course
additional_content = {
    'PYTHON101': {  # Python Basics
        'new_lessons': [
            {
                'title': 'Loops: For and While',
                'description': 'Master iteration with for and while loops',
                'content': '''<h3>For Loops</h3>
<p>The for loop is used to iterate over a sequence (list, tuple, string, etc.).</p>
<pre>fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)</pre>

<h3>While Loops</h3>
<p>The while loop executes as long as a condition is true.</p>
<pre>x = 1
while x &lt; 5:
    print(x)
    x += 1</pre>

<h3>Loop Control Statements</h3>
<ul>
<li><strong>break:</strong> Exits the loop</li>
<li><strong>continue:</strong> Skips to the next iteration</li>
<li><strong>pass:</strong> Does nothing</li>
</ul>''',
                'order': 4,
            },
            {
                'title': 'Lists and Collections',
                'description': 'Working with lists, tuples, and dictionaries',
                'content': '''<h3>Lists</h3>
<p>Lists are ordered, changeable, and allow duplicate elements.</p>
<pre>my_list = [1, 2, 3, "hello", 3.14]
print(my_list[0])  # Access by index
my_list.append(4)   # Add element</pre>

<h3>Tuples</h3>
<p>Tuples are immutable (cannot be changed after creation).</p>
<pre>my_tuple = (1, 2, 3)
print(my_tuple[1])  # Access element</pre>

<h3>Dictionaries</h3>
<p>Dictionaries store key-value pairs.</p>
<pre>person = {"name": "John", "age": 30}
print(person["name"])
person["age"] = 31</pre>''',
                'order': 5,
            },
            {
                'title': 'String Operations',
                'description': 'Manipulating and formatting strings',
                'content': '''<h3>String Methods</h3>
<pre>text = "Hello Python"
print(text.lower())        # hello python
print(text.upper())        # HELLO PYTHON
print(text.replace("Python", "World"))  # Hello World</pre>

<h3>String Formatting</h3>
<pre>name = "Alice"
age = 25
print(f"Name: {name}, Age: {age}")  # f-strings</pre>

<h3>String Slicing</h3>
<pre>text = "Python"
print(text[0:3])   # Pyt
print(text[-3:])   # hon</pre>''',
                'order': 6,
            },
        ]
    },
    'PYTHON201': {  # Functions and Modules
        'new_lessons': [
            {
                'title': 'Lambda Functions',
                'description': 'Anonymous functions and functional programming',
                'content': '''<h3>Lambda Functions</h3>
<p>Lambda functions are small anonymous functions created with the lambda keyword.</p>
<pre>square = lambda x: x ** 2
print(square(5))  # Output: 25</pre>

<h3>Using with map(), filter(), reduce()</h3>
<pre>numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
even = list(filter(lambda x: x % 2 == 0, numbers))</pre>''',
                'order': 4,
            },
            {
                'title': 'Error Handling',
                'description': 'Try-except blocks and exception handling',
                'content': '''<h3>Try-Except Blocks</h3>
<pre>try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"Error: {e}")
finally:
    print("This always runs")</pre>

<h3>Common Exceptions</h3>
<ul>
<li>ValueError: Invalid argument type</li>
<li>TypeError: Wrong data type</li>
<li>IndexError: Index out of range</li>
<li>KeyError: Dictionary key not found</li>
</ul>''',
                'order': 5,
            },
        ]
    },
    'PYTHON301': {  # OOP
        'new_lessons': [
            {
                'title': 'Encapsulation and Abstraction',
                'description': 'Data hiding and abstract base classes',
                'content': '''<h3>Encapsulation</h3>
<p>Encapsulation is bundling data and methods together within a class.</p>
<pre>class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute
    
    def deposit(self, amount):
        self.__balance += amount
    
    def get_balance(self):
        return self.__balance</pre>

<h3>Abstraction</h3>
<p>Abstract classes define methods that must be implemented by subclasses.</p>
<pre>from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass</pre>''',
                'order': 4,
            },
            {
                'title': 'Special Methods (Dunder Methods)',
                'description': 'Magic methods like __str__, __repr__, __add__',
                'content': '''<h3>Common Dunder Methods</h3>
<pre>class Person:
    def __init__(self, name):
        self.name = name
    
    def __str__(self):
        return f"Person: {self.name}"
    
    def __repr__(self):
        return f"Person('{self.name}')"
    
    def __add__(self, other):
        return f"{self.name} and {other.name}"</pre>''',
                'order': 5,
            },
        ]
    },
    'PYTHON401': {  # Django
        'new_lessons': [
            {
                'title': 'Admin Interface',
                'description': 'Customize Django admin panel',
                'content': '''<h3>Register Models in Admin</h3>
<pre>from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('title', 'content')</pre>''',
                'order': 4,
            },
            {
                'title': 'Forms and Validation',
                'description': 'Creating and validating Django forms',
                'content': '''<h3>Django Forms</h3>
<pre>from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'category']</pre>

<h3>Custom Validation</h3>
<pre>def clean_title(self):
    title = self.cleaned_data.get('title')
    if len(title) &lt; 5:
        raise forms.ValidationError("Title must be at least 5 characters")</pre>''',
                'order': 5,
            },
        ]
    },
    'PYTHON501': {  # Data Science
        'new_lessons': [
            {
                'title': 'Advanced Pandas Operations',
                'description': 'GroupBy, merge, and pivot operations',
                'content': '''<h3>GroupBy Operations</h3>
<pre>import pandas as pd
df = pd.read_csv('sales.csv')
sales_by_region = df.groupby('region')['sales'].sum()
avg_price = df.groupby('product')['price'].mean()</pre>

<h3>Merging DataFrames</h3>
<pre>df1 = pd.read_csv('customers.csv')
df2 = pd.read_csv('orders.csv')
merged = pd.merge(df1, df2, on='customer_id')</pre>

<h3>Pivot Tables</h3>
<pre>pivot = df.pivot_table(values='sales', index='region', columns='product', aggfunc='sum')</pre>''',
                'order': 4,
            },
            {
                'title': 'Machine Learning Basics',
                'description': 'Introduction to scikit-learn',
                'content': '''<h3>Train-Test Split</h3>
<pre>from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)</pre>

<h3>Linear Regression</h3>
<pre>from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)</pre>

<h3>Model Evaluation</h3>
<pre>from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)</pre>''',
                'order': 5,
            },
        ]
    }
}

print("\n" + "="*60)
print("ADDING DETAILED CONTENT TO COURSES")
print("="*60 + "\n")

for course_code, content_data in additional_content.items():
    try:
        course = Course.objects.get(course_code=course_code)
        print(f"\n📚 Course: {course.title}")
        
        for lesson_data in content_data['new_lessons']:
            lesson, created = Lesson.objects.get_or_create(
                course=course,
                title=lesson_data['title'],
                defaults={
                    'description': lesson_data['description'],
                    'content': lesson_data['content'],
                    'order': lesson_data['order'],
                    'is_published': True,
                }
            )
            
            if created:
                print(f"  ✓ Added Lesson: {lesson.title}")
            else:
                print(f"  • Lesson already exists: {lesson.title}")
    
    except Course.DoesNotExist:
        print(f"✗ Course {course_code} not found")

print("\n" + "="*60)
print("✅ CONTENT ADDED SUCCESSFULLY!")
print("="*60)
print("\nEnhanced courses now have:")
print("• Initial 3 lessons per course")
print("• 2-3 additional detailed lessons")
print("• Rich HTML content with code examples")
print("• Total: 6-7 lessons per course\n")
