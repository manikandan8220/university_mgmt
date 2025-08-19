from django import forms
from .models import University, Department, Course

class UniversityForm(forms.ModelForm):
    class Meta:
        model = University
        fields = ["name", "location"]

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["university", "name"]

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["department", "title", "credits"]
