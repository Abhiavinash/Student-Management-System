from django.urls import path
from . import views

urlpatterns = [
    path('portfolio/<str:username>/', views.portfolio, name='portfolio'),
    path('my-projects/', views.my_projects, name='my_projects'),
    path('create-project/', views.create_project, name='create_project'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
    path('project/<int:pk>/edit/', views.edit_project, name='edit_project'),
    path('project/<int:pk>/delete/', views.delete_project, name='delete_project'),
    path('project/<int:pk>/review/', views.add_review, name='add_review'),
    path('showcase/', views.projects_showcase, name='projects_showcase'),
]
