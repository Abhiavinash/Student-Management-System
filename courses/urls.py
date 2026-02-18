from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('course/<int:pk>/', views.course_detail, name='course_detail'),
    path('course/<int:pk>/enroll/', views.enroll_course, name='enroll_course'),
    path('my-courses/', views.my_courses, name='my_courses'),
    path('course/<int:course_pk>/lesson/<int:lesson_pk>/', views.view_lesson, name='view_lesson'),
    path('instructor-courses/', views.instructor_courses, name='instructor_courses'),
    path('create-course/', views.create_course, name='create_course'),
    path('course/<int:pk>/edit/', views.edit_course, name='edit_course'),
    path('course/<int:course_pk>/add-lesson/', views.add_lesson, name='add_lesson'),
]
