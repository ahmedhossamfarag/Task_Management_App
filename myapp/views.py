from datetime import timezone
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from myapp.models import Project, ProjectForm, Task, TaskForm
from guardian.shortcuts import assign_perm
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods

# Create your views here.
@login_required
def dashboard(request):
    projects = request.user.projects.all()
    return render(request, 'dashboard.html', {'projects': projects})

@login_required
def project(request, project_id):
    instance = Project.objects.get(pk=project_id)
    if not request.user.has_perm('view_project', instance):
        return HttpResponseForbidden("You do not have permission to view this project.")
    return render(request, 'project.html', {'project': instance})

@login_required
def task(request, task_id):
    instance = Task.objects.get(pk=task_id)
    if not request.user.has_perm('view_task', instance):
        return HttpResponseForbidden("You do not have permission to view this task.")
    return render(request, 'task.html', {'task': instance})

@login_required
def project_form(request, project_id=None):
    if request.method == 'POST':
        if project_id:
            instance = Project.objects.get(pk=project_id)
            if not request.user.has_perm('change_project', instance):
                return HttpResponseForbidden("You do not have permission to edit this project.")
            form = ProjectForm(request.POST, instance=instance)
            if form.is_valid():
                form.save(commit=False)
                form.updated_at = timezone.now()
                form.save()
        else:
            form = ProjectForm(request.POST)
            if form.is_valid():
                project = form.save(commit=False)
                project.owner = request.user
                now = timezone.now()
                project.created_at = now
                project.updated_at = now
                project.save()
                assign_perm('view_project', request.user, project)
                assign_perm('change_project', request.user, project)
                return redirect('project_detail', project_id=project.id)
        pass
    return render(request, 'project_form.html', {'form': ProjectForm()})

@login_required
def task_form(request, project_id=None, task_id=None):
    if request.method == 'POST':
        if task_id:
            instance = Task.objects.get(pk=task_id)
            if not request.user.has_perm('change_task', instance):
                return HttpResponseForbidden("You do not have permission to edit this task.")
            form = TaskForm(request.POST, instance=instance)
            if form.is_valid():
                form.save(commit=False)
                form.updated_at = timezone.now()
                form.save()
        else:
            project = Project.objects.get(pk=project_id)
            if not request.user.has_perm('change_project', project):
                return HttpResponseForbidden("You do not have permission to add tasks to this project.")
            form = TaskForm(request.POST)
            if form.is_valid():
                task = form.save(commit=False)
                task.project = project
                now = timezone.now()
                task.created_at = now
                task.updated_at = now
                task.save()
                assign_perm('view_task', request.user, task)
                assign_perm('change_task', request.user, task)
                if task.assigned_to:
                    assign_perm('view_task', task.assigned_to, task)
                return redirect('task_detail', task_id=task.id)
        pass
    return render(request, 'task_form.html', {'form': TaskForm()})


@login_required
@require_http_methods(["POST"])
def add_member(request, project_id):
    project = Project.objects.get(pk=project_id)
    if not request.user.has_perm('change_project', project):
        return HttpResponseForbidden("You do not have permission to add members to this project.")
    username = request.POST['username']
    user = User.objects.get(username=username)
    project.members.add(user)
    assign_perm('view_project', user, project)