from django.shortcuts import render, redirect, get_object_or_404
from .forms import PostForm
from .models import Post
from django.core.paginator import Paginator
from django.contrib.sessions.models import Session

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





def detail_post(request, post_id):
    post = Post.objects.filter(id = post_id).first()
    post.views_count += 1
    post.save()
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


from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Post

def list_posts(request):
    posts_list = Post.objects.all().order_by('id')
    paginator = Paginator(posts_list, 7) 
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    # Foydalanuvchi layk bosgan postlar ID ro'yxati
    liked_post_ids = []
    
    # Agar sessiya kaliti mavjud bo'lsa, tekshiramiz
    if request.session.session_key:
        session_key = request.session.session_key
        # Sahifadagi postlar orasidan joriy sessiya layk bosganlarini qidiramiz
        liked_post_ids = Post.objects.filter(
            id__in=[p.id for p in page_obj],
            likes__session_key=session_key
        ).values_list('id', flat=True)
        
    return render(
        request=request, 
        template_name='get_posts.html', 
        context={
            'page_obj': page_obj,
            'liked_post_ids': list(liked_post_ids) # HTMLga ro'yxat shaklida boradi
        }
    )



from django.shortcuts import get_object_or_404, render
from django.contrib.sessions.models import Session
from .models import Post, LikeSession

def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    # Sessiya kaliti bo'lmasa, yaratamiz
    if not request.session.session_key:
        request.session.create()
        
    session_key = request.session.session_key
    session_obj, created = LikeSession.objects.get_or_create(session_key=session_key)
    
    liked_post_ids = []
    
    # Layk bosilgan bo'lsa o'chiramiz, bosilmagan bo'lsa qo'shamiz
    if post.likes.filter(session_key=session_key).exists():
        post.likes.remove(session_obj)
        # O'chirilgan bo'lsa, liked_post_ids ro'yxati bo'sh qoladi
    else:
        post.likes.add(session_obj)
        # Qo'shilgan bo'lsa, joriy post ID sini ro'yxatga kiritamiz
        liked_post_ids = [post.id]
        
    context = {
        'post': post,
        'liked_post_ids': liked_post_ids
    }
    
    # Faqat like.html shablonini o'zini qaytaramiz (HTMX outerHTML bilan almashtiradi)
    return render(request, 'like.html', context)





from .models import Comment

def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if not request.session.session_key:
        request.session.create()

    name = request.POST.get('author', 'Anonim')
    body = request.POST.get('body')

    Comment.objects.create(
        post=post,
        author=name,
        session_key=request.session.session_key,
        body=body
    )
    return redirect('/get_posts/')

