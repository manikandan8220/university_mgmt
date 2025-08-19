from rest_framework import serializers
from .models import University, Department, Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["id", "department", "title", "credits"]

class DepartmentSerializer(serializers.ModelSerializer):
    # Nested courses inside department response (read-only)
    courses = CourseSerializer(many=True, read_only=True)

    class Meta:
        model = Department
        fields = ["id", "name", "university", "courses"]

class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        fields = ["id", "name", "location"]
