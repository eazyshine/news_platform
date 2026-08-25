from django.urls import path
from . import views


urlpatterns = [path('create_post/', views.create_post),
               path('get_posts/', views.list_posts),
               path('update_post/<int:post_id>/', views.update_posts),
               path('detail_post/<int:post_id>/', views.detail_post),
               path('delete/<int:post_id>/', views.delete_post),
               path('', views.list_posts, name='home'),
               path('likes/<int:post_id>/', views.like_post),
               path('comment/<int:post_id>/', views.add_comment)
              ]