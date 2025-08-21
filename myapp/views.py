from datetime import datetime
import json
from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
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
    owned_projects = request.user.project_set.all()
    return render(request, 'dashboard.html', {'projects': projects, 'owned_projects': owned_projects})

@login_required
def project(request, project_id):
    instance = Project.objects.get(pk=project_id)
    if not request.user.has_perm('view_project', instance):
        return HttpResponseForbidden("You do not have permission to view this project.")
    tasks = instance.task_set.all()
    assigned_tasks = tasks.filter(assigned_to=request.user)
    pending_tasks = assigned_tasks.filter(status='Pending')
    in_progress_tasks = assigned_tasks.filter(status='In Progress')
    completed_tasks = assigned_tasks.filter(status='Completed')
    members = instance.members.all()
    can_edit = request.user.has_perm('change_project', instance)
    return render(request, 'project.html', {'project': instance, 'tasks': tasks, 'assigned_tasks': assigned_tasks, 'pending_tasks': pending_tasks, 'in_progress_tasks': in_progress_tasks, 'completed_tasks': completed_tasks, 'members': members, 'can_edit': can_edit})

@login_required
def task(request, task_id):
    instance = Task.objects.get(pk=task_id)
    if not request.user.has_perm('view_task', instance):
        return HttpResponseForbidden("You do not have permission to view this task.")
    can_edit = request.user.has_perm('change_task', instance)
    return render(request, 'task.html', {'task': instance, 'can_edit': can_edit})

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
                form.updated_at = datetime.now()
                form.save()
                return redirect('project_detail', project_id=project_id)
        else:
            form = ProjectForm(request.POST)
            if form.is_valid():
                project = form.save(commit=False)
                project.owner = request.user
                project.save()
                project.members.add(request.user)
                assign_perm('view_project', request.user, project)
                assign_perm('change_project', request.user, project)
                return redirect('project_detail', project_id=project.id)
        return render(request, 'project_form.html', {'form': form})
    if project_id:
        instance = Project.objects.get(pk=project_id)
        if not request.user.has_perm('change_project', instance):
            return HttpResponseForbidden("You do not have permission to edit this project.")
        form = ProjectForm(instance=instance)
        return render(request, 'project_form.html', {'form': form})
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
                task = form.save(commit=False)
                task.updated_at = datetime.now()
                task.save()
                if task.assigned_to:
                    assign_perm('view_task', task.assigned_to, task)
                return redirect('task_detail', task_id=task_id)
            project = instance.project
        else:
            project = Project.objects.get(pk=project_id)
            if not request.user.has_perm('change_project', project):
                return HttpResponseForbidden("You do not have permission to add tasks to this project.")
            form = TaskForm(request.POST)
            if form.is_valid():
                task = form.save(commit=False)
                task.project = project
                task.save()
                assign_perm('view_task', request.user, task)
                assign_perm('change_task', request.user, task)
                if task.assigned_to:
                    assign_perm('view_task', task.assigned_to, task)
                return redirect('task_detail', task_id=task.id)
        return render(request, 'task_form.html', {'form': form, 'members': project.members.all()})
    if task_id:
        task = Task.objects.get(pk=task_id)
        if not request.user.has_perm('change_task', task):
            return HttpResponseForbidden("You do not have permission to edit this task.")
        form = TaskForm(instance=task)
        return render(request, 'task_form.html', {'form': form, 'members': task.project.members.all()})
    return render(request, 'task_form.html', {'form': TaskForm(), 'members': Project.objects.get(pk=project_id).members.all()})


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
    return redirect('project_detail', project_id=project_id)
    

@login_required
@require_http_methods(["POST"])
def update_status(request, task_id):
    task = Task.objects.get(pk=task_id)
    if not request.user == task.assigned_to:
        return HttpResponseForbidden("You do not have permission to update the status of this task.")
    data = json.loads(request.body)
    status = data.get('status')
    if status not in ['Pending', 'In Progress', 'Completed']:
        return HttpResponseForbidden("Invalid status.")
    task.status = status
    task.save()
    return HttpResponse(status=200)


def search_users(request):
    query = request.GET.get('q')
    if not query:
        return JsonResponse([], safe=False)
    results = User.objects.filter(username__icontains=query)
    return JsonResponse(list(results.values_list('username', flat=True)), safe=False)