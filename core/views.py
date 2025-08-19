from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import University, Department, Course
from .serializers import UniversitySerializer, DepartmentSerializer, CourseSerializer

class UniversityViewSet(viewsets.ModelViewSet):
    queryset = University.objects.all().order_by("id")
    serializer_class = UniversitySerializer
    permission_classes = [AllowAny]

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all().order_by("id")
    serializer_class = DepartmentSerializer
    permission_classes = [AllowAny]

    # support nested route /universities/{university_pk}/departments/
    def get_queryset(self):
        university_id = self.kwargs.get("university_pk")
        if university_id:
            return self.queryset.filter(university_id=university_id)
        return self.queryset

    def perform_create(self, serializer):
        # if called via nested route, attach university automatically
        university_id = self.kwargs.get("university_pk")
        if university_id:
            serializer.save(university_id=university_id)
        else:
            serializer.save()

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by("id")
    serializer_class = CourseSerializer
    permission_classes = [AllowAny]
