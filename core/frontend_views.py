from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from .models import University, Department, Course
from .forms import UniversityForm, DepartmentForm, CourseForm

class HomeView(TemplateView):
    template_name = "core/home.html"

# Universities
class UniversityListView(ListView):
    template_name = "core/universities_list.html"
    model = University
    context_object_name = "universities"
    paginate_by = 10

class UniversityCreateView(CreateView):
    template_name = "core/university_form.html"
    model = University
    form_class = UniversityForm
    success_url = reverse_lazy("universities_list")

class UniversityUpdateView(UpdateView):
    template_name = "core/university_form.html"
    model = University
    form_class = UniversityForm
    success_url = reverse_lazy("universities_list")

class UniversityDeleteView(DeleteView):
    template_name = "core/university_form.html"
    model = University
    success_url = reverse_lazy("universities_list")

# Departments
class DepartmentListView(ListView):
    template_name = "core/departments_list.html"
    model = Department
    context_object_name = "departments"
    paginate_by = 10

class DepartmentCreateView(CreateView):
    template_name = "core/department_form.html"
    model = Department
    form_class = DepartmentForm
    success_url = reverse_lazy("departments_list")

class DepartmentUpdateView(UpdateView):
    template_name = "core/department_form.html"
    model = Department
    form_class = DepartmentForm
    success_url = reverse_lazy("departments_list")

class DepartmentDeleteView(DeleteView):
    template_name = "core/department_form.html"
    model = Department
    success_url = reverse_lazy("departments_list")

# Courses
class CourseListView(ListView):
    template_name = "core/courses_list.html"
    model = Course
    context_object_name = "courses"
    paginate_by = 10

class CourseCreateView(CreateView):
    template_name = "core/course_form.html"
    model = Course
    form_class = CourseForm
    success_url = reverse_lazy("courses_list")

class CourseUpdateView(UpdateView):
    template_name = "core/course_form.html"
    model = Course
    form_class = CourseForm
    success_url = reverse_lazy("courses_list")

class CourseDeleteView(DeleteView):
    template_name = "core/course_form.html"
    model = Course
    success_url = reverse_lazy("courses_list")
