from django.shortcuts import render, redirect
from .models import Photo

def index(request):
    photos = Photo.objects.all()
    return render(request, 'index.html', {'photos': photos})

def add(request):
    if request.method == 'POST':
        Photo.objects.create(
            name=request.POST['name'],
            img=request.FILES['img']
        )
        return redirect('index')
    return render(request, 'add.html')

def edit(request, id):
    photo = Photo.objects.get(id=id)
    if request.method == 'POST':
        photo.name = request.POST['name']
        if 'img' in request.FILES:
            photo.img = request.FILES['img']
        photo.save()
        return redirect('index')
    return render(request, 'edit.html', {'photo': photo})

def delete(request, id):
    Photo.objects.get(id=id).delete()
    return redirect('index')