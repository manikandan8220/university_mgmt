from django.db import models

class University(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Department(models.Model):
    university = models.ForeignKey(
        University, related_name="departments", on_delete=models.CASCADE
    )
    name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} - {self.university.name}"

class Course(models.Model):
    department = models.ForeignKey(
        Department, related_name="courses", on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    credits = models.IntegerField(default=3)

    def __str__(self):
        return self.title
