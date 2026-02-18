# Student Management System - Learning Management System (LMS)

A comprehensive web-based Learning Management System built with Django. Manage courses, assignments, student enrollment, and project portfolios with a modern, responsive web interface.

## Features

### Authentication & User Profiles
- **Role-Based Access Control**: Student, Instructor, and Admin roles
- **User Registration**: Easy signup with role selection
- **User Profiles**: Customizable profiles with bio, skills, and social links
- **Email/Username Login**: Flexible login options

### Course Management
- **Browse Courses**: View all available courses with filtering
- **Course Enrollment**: Students can enroll in courses
- **Course Details**: Comprehensive course information including level, duration, credits, and capacity
- **Lessons**: Structured lessons with rich HTML content
- **Course Progress**: Track enrollment and capacity status

### Assignments & Grading
- **Create Assignments**: Instructors can create assignments with due dates
- **Student Submissions**: Students can submit assignments with file uploads
- **Automatic Late Detection**: System automatically marks late submissions
- **Grading System**: Instructors can grade submissions and provide feedback
- **Grade Tracking**: Students can view their grades and feedback

### Project Portfolio
- **Showcase Projects**: Students can create and showcase their projects
- **Public/Private Projects**: Control project visibility
- **Project Reviews**: Other users can review and rate projects
- **Skills Display**: List technologies and skills used in projects

### Admin Features
- **Django Admin Panel**: Manage all system data
- **User Management**: Create, edit, delete users
- **Course Administration**: Full control over courses and content
- **Content Moderation**: Approve and manage user submissions

### UI/UX
- **Bootstrap 5 Design**: Modern, responsive interface
- **Mobile Friendly**: Works seamlessly on all devices
- **Navigation**: Intuitive menu with role-based options
- **User Feedback**: Messages and alerts for user actions
- **Progress Visualization**: Progress bars for course capacity

## Project Structure

```
student_management_system/
├── manage.py                           # Django management script
├── db.sqlite3                          # SQLite database
├── requirements.txt                    # Project dependencies
├── README.md                           # This file
├── create_demo_users.py                # Create demo accounts script
├── create_demo_courses.py              # Create demo courses script
├── add_course_content.py               # Add course lessons script
├── add_more_assignments.py             # Add assignments script
│
├── student_management_system/          # Project configuration
│   ├── __init__.py
│   ├── settings.py                     # Django settings
│   ├── urls.py                         # URL routing
│   ├── wsgi.py                         # WSGI configuration
│   ├── asgi.py                         # ASGI configuration
│
├── accounts/                           # User authentication app
│   ├── migrations/
│   ├── models.py                       # UserProfile model
│   ├── views.py                        # Auth views
│   ├── forms.py                        # Auth forms
│   ├── urls.py                         # Auth URLs
│   ├── admin.py                        # Admin config
│
├── courses/                            # Course management app
│   ├── migrations/
│   ├── templatetags/
│   │   ├── custom_filters.py          # Custom template filters
│   ├── models.py                       # Course, Enrollment, Lesson models
│   ├── views.py                        # Course views
│   ├── forms.py                        # Course forms
│   ├── urls.py                         # Course URLs
│   ├── admin.py                        # Admin config
│
├── assignments/                        # Assignment management app
│   ├── migrations/
│   ├── models.py                       # Assignment, Submission models
│   ├── views.py                        # Assignment views
│   ├── forms.py                        # Assignment forms
│   ├── urls.py                         # Assignment URLs
│   ├── admin.py                        # Admin config
│
├── projects/                           # Project portfolio app
│   ├── migrations/
│   ├── models.py                       # Project, ProjectReview models
│   ├── views.py                        # Project views
│   ├── forms.py                        # Project forms
│   ├── urls.py                         # Project URLs
│   ├── admin.py                        # Admin config
│
├── students/                           # Legacy app
│   ├── migrations/
│   ├── templates/students/             # Student templates
│
├── templates/                          # Global templates
│   ├── base.html                       # Base template
│   ├── accounts/                       # Auth templates
│   ├── courses/                        # Course templates
│   ├── assignments/                    # Assignment templates
│   └── projects/                       # Project templates
│
└── static/                             # Static files
    ├── css/                            # Custom CSS
    └── js/                             # Custom JavaScript
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Navigate to the project directory:**
```bash
cd student_management_system
```

2. **(Optional) Create and activate a virtual environment:**

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run database migrations:**
```bash
python manage.py migrate
```

5. **(Optional) Create demo data:**
```bash
python create_demo_users.py
python create_demo_courses.py
python add_course_content.py
python add_more_assignments.py
```

6. **Create a superuser (admin account):**
```bash
python manage.py createsuperuser
```

7. **Start the development server:**
```bash
python manage.py runserver
```

8. **Access the application:**
- Web Interface: http://127.0.0.1:8000/
- Admin Panel: http://127.0.0.1:8000/admin/

## Demo Accounts

If you run the demo data scripts, the following accounts are created:

| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Admin |
| instructor | instructor123 | Instructor |
| student | student123 | Student |

## Usage

### Web Interface Navigation

#### For All Users
- **Home (`/`)**: Landing page, browse all courses
- **Courses (`/courses/`)**: Browse all available courses
- **My Profile (`/profile/`)**: View and edit user profile
- **Dashboard (`/dashboard/`)**: Role-specific dashboard

#### For Students
- **My Courses (`/my-courses/`)**: View enrolled courses
- **Enroll in Courses**: Click "Enroll Now" on any course page
- **View Lessons**: Access course content (only when enrolled)
- **My Assignments (`/my-assignments/`)**: View assigned work
- **Submit Assignments**: Upload assignment submissions
- **My Projects (`/my-projects/`)**: Manage portfolio projects
- **Project Showcase (`/projects/showcase/`)**: View other students' projects

#### For Instructors
- **My Courses (`/my-courses/`)**: Manage taught courses
- **Create Course (`/courses/create/`)**: Create new courses
- **Edit Course**: Modify course content
- **Add Lessons**: Create lesson content
- **Create Assignments**: Post assignments for students
- **Grade Submissions**: Review and grade student work

#### For Admins
- **Admin Panel (`/admin/`)**: Full system administration
- Access all features plus user and content management

### Admin Panel

Access the admin panel at `/admin/` with superuser credentials to:
- Manage user accounts and profiles
- Create and manage courses
- Add lessons and assignments
- Review student submissions
- Manage all system content

## Database Models

### accounts/models.py
- **UserProfile**: Extended user model with role, bio, skills, social links

### courses/models.py
- **Course**: Course information (title, description, instructor, level, dates, capacity)
- **Enrollment**: Student course enrollment with status and grades
- **Lesson**: Course lessons with HTML content

### assignments/models.py
- **Assignment**: Assignment details (due date, max marks, file attachment)
- **Submission**: Student submissions with files, status, and grades

### projects/models.py
- **Project**: Student projects with description, technologies, visibility
- **ProjectReview**: Reviews and ratings on projects

## Features in Detail

### Course Enrollment System
- Students can browse available courses
- Enroll in courses with available capacity
- View course details before enrolling
- See enrollment status on course pages
- Track course progress

### Lesson Management
- Organized course content
- Rich HTML formatting for lessons
- Ordered lesson sequence
- Published/draft status control
- Lesson descriptions and metadata

### Assignment Workflow
1. Instructor creates assignment with due date
2. Student views assignment details
3. Student submits assignment (with or without files)
4. System auto-detects late submissions
5. Instructor grades submission and provides feedback
6. Student views grade and feedback

### Project Portfolio
1. Student creates project entry
2. Add project details and technologies
3. Control visibility (public/private)
4. Featured/showcase option
5. Other users can review and rate projects

### Role-Based Access
- **Students**: Can view courses, enroll, submit work, create projects
- **Instructors**: Can manage courses, create assignments, grade work
- **Admins**: Full system access via Django admin

### Data Validation
- Unique email addresses
- Course capacity limits
- Late submission detection
- Form validation with error messages
- File upload validation

## Django Management Commands

```bash
# Create migrations for model changes
python manage.py makemigrations

# Apply pending migrations
python manage.py migrate

# Create a new superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Access Django shell
python manage.py shell

# Run tests
python manage.py test

# Create demo data
python create_demo_users.py
python create_demo_courses.py
python add_course_content.py
python add_more_assignments.py
```

## Security Features

- CSRF protection on all forms
- SQL injection prevention via ORM
- XSS protection with template escaping
- Password hashing for user accounts
- Login required decorators on protected views
- Role-based access control
- User permission validation

## Customization

### Add a New Course
1. Login as instructor
2. Navigate to "My Courses"
3. Click "Create Course"
4. Fill in course details
5. Add lessons and assignments

### Add Lessons to a Course
1. Go to course page
2. Click "Add Lesson" (as instructor)
3. Enter lesson title and content
4. Save lesson

### Create Assignments
1. Go to course page
2. Click "View Assignments"
3. Create assignment with due date and max marks
4. Students can submit by deadline

### Modify Templates
Edit HTML files in `templates/` to change appearance:
- Update Bootstrap classes
- Modify layouts and styling
- Customize forms

### Update Settings
Edit [student_management_system/settings.py](student_management_system/settings.py) for:
- Database settings
- Allowed hosts
- Time zone
- Language preferences
- Debug mode

## Troubleshooting

### Common Issues

**"ModuleNotFoundError: No module named 'django'"**
- Install dependencies: `pip install -r requirements.txt`

**"django.db.utils.OperationalError: no such table"**
- Run migrations: `python manage.py migrate`

**"Port 8000 already in use"**
- Use a different port: `python manage.py runserver 8001`

**"TemplateSyntaxError: Invalid filter"**
- Make sure all template tags are loaded properly
- Check custom_filters are in templatetags directory

**Students can't access course lessons**
- Verify student is enrolled in the course
- Check lesson is published (is_published=True)

**Submissions not appearing for grading**
- Check student has submitted assignment
- Verify view permissions for instructor

### Database Issues

If you encounter database issues, reset the database:
```bash
# Remove the old database (Windows)
del db.sqlite3

# Run migrations again
python manage.py migrate

# Create a new superuser
python manage.py createsuperuser
```

## Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Update `ALLOWED_HOSTS` with your domain
3. Set a strong `SECRET_KEY`
4. Use PostgreSQL or MySQL instead of SQLite
5. Use Gunicorn or uWSGI for production server
6. Configure static files with WhiteNoise or CDN
7. Set up HTTPS/SSL
8. Use environment variables for sensitive settings
9. Configure email backend for notifications
10. Set up database backups

## Performance Optimization

- Use database query optimization (select_related, prefetch_related)
- Implement caching for frequently accessed data
- Compress static files
- Use CDN for static assets
- Optimize images
- Enable gzip compression

## Future Enhancements

Potential improvements:
- Real-time notifications
- Video lessons support
- Discussion forums
- Peer review system
- Attendance tracking
- Certificate generation
- Progress analytics
- Bulk operations
- API with Django REST Framework
- Mobile app
- Payment integration
- Advanced search and filtering
- Automated grading

## Technologies Used

- **Django 6.0.2**: Web framework
- **Bootstrap 5.3.0**: CSS framework
- **SQLite3**: Database
- **Python 3.8+**: Programming language

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, refer to:
- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Python Documentation: https://docs.python.org/

## Contributors

Created as a comprehensive LMS solution for educational institutions.

---

**Last Updated**: February 18, 2026
**Version**: 2.0 - Full LMS Implementation
# LMS
# LMS
