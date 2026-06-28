from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Project
from .forms import ProjectForm

# Create your views here.


def projects(request):
    projects = Project.objects.all()
    context = {'projects':projects}
    return render(request,"projects/projects.html", context)

def project(request, pk):

    projects = Project.objects.get(id=pk)

    context = {
        'pk':pk,
        'project_obj':projects
    }
    return render(request, "projects/single_project.html", context)


def create_project(request):
    form = ProjectForm()
    if request.method=="POST":
        data = request.POST
        print(data)
        form = ProjectForm(data=data)
        if form.is_valid():
            form.save()
            return redirect('projects')
    context = {'form':form}
    return render(request, 'projects/project_form.html', context)


def update_project(request, pk):
    project_id = Project.objects.get(id=pk)
    print(project_id)
    form = ProjectForm(instance=project_id)

    if request.method=="POST":
        data = request.POST
        form = ProjectForm(data=data, instance=project_id)
        if form.is_valid():
            form.save()
            return redirect('projects')

    context = {'form':form}

    return render(request, 'projects/project_form.html', context)

def delete_project(request, pk):
    project = Project.objects.get(id=pk)

    if request.method=="POST":
        project.delete()
        return redirect('projects')
    return render(request, 'projects/delete_template.html',{'project':project, 'id':id})