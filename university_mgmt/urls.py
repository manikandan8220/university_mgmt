"""
URL configuration for university_mgmt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from core.frontend_views import (
    HomeView,
    UniversityListView, UniversityCreateView, UniversityUpdateView, UniversityDeleteView,
    DepartmentListView, DepartmentCreateView, DepartmentUpdateView, DepartmentDeleteView,
    CourseListView, CourseCreateView, CourseUpdateView, CourseDeleteView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # API
    path('api/', include('core.urls')),

    # Frontend (Bootstrap templates)
    path('', HomeView.as_view(), name='home'),

    path('universities/', UniversityListView.as_view(), name='universities_list'),
    path('universities/add/', UniversityCreateView.as_view(), name='university_add'),
    path('universities/<int:pk>/edit/', UniversityUpdateView.as_view(), name='university_edit'),
    path('universities/<int:pk>/delete/', UniversityDeleteView.as_view(), name='university_delete'),

    path('departments/', DepartmentListView.as_view(), name='departments_list'),
    path('departments/add/', DepartmentCreateView.as_view(), name='department_add'),
    path('departments/<int:pk>/edit/', DepartmentUpdateView.as_view(), name='department_edit'),
    path('departments/<int:pk>/delete/', DepartmentDeleteView.as_view(), name='department_delete'),

    path('courses/', CourseListView.as_view(), name='courses_list'),
    path('courses/add/', CourseCreateView.as_view(), name='course_add'),
    path('courses/<int:pk>/edit/', CourseUpdateView.as_view(), name='course_edit'),
    path('courses/<int:pk>/delete/', CourseDeleteView.as_view(), name='course_delete'),
]

