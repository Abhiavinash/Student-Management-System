from django.urls import path
from . import views

urlpatterns = [
    path('course/<int:course_pk>/assignments/', views.assignment_list, name='assignment_list'),
    path('assignment/<int:pk>/', views.assignment_detail, name='assignment_detail'),
    path('assignment/<int:pk>/submit/', views.submit_assignment, name='submit_assignment'),
    path('course/<int:course_pk>/create-assignment/', views.create_assignment, name='create_assignment'),
    path('submission/<int:pk>/grade/', views.grade_submission, name='grade_submission'),
    path('my-assignments/', views.my_assignments, name='my_assignments'),
]
