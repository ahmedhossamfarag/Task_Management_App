from django import forms
from django.db import models
from django.contrib.auth.models import User
from django.forms import ModelForm
from django.core.validators import MinLengthValidator

# Create your models here.

    
class Project(models.Model):
    name = models.CharField(max_length=100, validators=[MinLengthValidator(3, message="Project name must be at least 3 characters long")])
    description = models.TextField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    members = models.ManyToManyField(User, related_name='projects', blank=True)
    

    def __str__(self):
        return self.name
    
    
class Task(models.Model):
    title = models.CharField(max_length=200, validators=[MinLengthValidator(3, message="Task title must be at least 3 characters long")])
    description = models.TextField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=[(0, 'Pending'), (1, 'In Progress'), (2, 'Completed')], default='Pending')
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.title
    

class ProjectForm(ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description']
        
class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'assigned_to']
        
    due_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
