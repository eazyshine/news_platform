from django.shortcuts import render, redirect
from .forms import PostForm
from .models import Post

# Create your views here.

def create_post(request):
    form  = PostForm()
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/get_posts/')
    return render(
        request = request,
        template_name = 'create_post.html',
        context = {'form': form}
    )



def list_posts(request):
    posts = Post.objects.all()
    return render(
        request = request,
        template_name = 'get_posts.html',
        context = {'posts': posts}
    )



def detail_post(request, post_id):
    post = Post.objects.filter(id = post_id).first()
    return render(
        request = request,
        template_name = 'detail_post.html',
        context = {'post': post}
    )



def update_posts(request, post_id):
    post = Post.objects.filter(id= post_id).first()
    form  = PostForm(instance = post)
    if request.method == 'POST':
        form = PostForm(instance= post, data= request.POST, files= request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/get_posts/')
    return render(
        request = request,
        template_name='create_post.html',
        context = {'form': form}
    )



def delete_post(request, post_id):
    post = Post.objects.filter(id = post_id).first()
    if post:
        post.delete()
        return redirect('/get_posts/')
    return render(
        request = request,
        template_name = 'detail_post.html',
        context = {'post': post}
    )