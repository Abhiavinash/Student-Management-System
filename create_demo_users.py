import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import UserProfile

# Create admin user
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@lms.com', 'admin123')
    UserProfile.objects.create(user=admin, role='admin')
    print("✓ Admin account created: admin / admin123")
else:
    print("• Admin account already exists")

# Create instructor user
if not User.objects.filter(username='instructor').exists():
    instructor = User.objects.create_user(
        username='instructor',
        email='instructor@lms.com',
        password='instructor123',
        first_name='John',
        last_name='Instructor'
    )
    UserProfile.objects.create(user=instructor, role='instructor')
    print("✓ Instructor account created: instructor / instructor123")
else:
    print("• Instructor account already exists")

# Create student user
if not User.objects.filter(username='student').exists():
    student = User.objects.create_user(
        username='student',
        email='student@lms.com',
        password='student123',
        first_name='Jane',
        last_name='Student'
    )
    UserProfile.objects.create(user=student, role='student')
    print("✓ Student account created: student / student123")
else:
    print("• Student account already exists")

print("\nDEMO ACCOUNTS READY:")
print("═" * 50)
print("Admin:      admin / admin123")
print("Instructor: instructor / instructor123")
print("Student:    student / student123")
print("═" * 50)
