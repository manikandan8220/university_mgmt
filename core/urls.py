from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers
from .views import UniversityViewSet, DepartmentViewSet, CourseViewSet

# base router
router = DefaultRouter()
router.register(r'universities', UniversityViewSet, basename='university')
router.register(r'departments', DepartmentViewSet, basename='department')
router.register(r'courses', CourseViewSet, basename='course')

# nested: /api/universities/{university_id}/departments/
uni_router = routers.NestedDefaultRouter(router, r'universities', lookup='university')
uni_router.register(r'departments', DepartmentViewSet, basename='university-departments')

urlpatterns = [
    path('', include(router.urls)),
    path('', include(uni_router.urls)),
]
