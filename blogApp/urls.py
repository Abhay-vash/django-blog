from django.contrib import admin
from django.urls import path


from .views import (
    PostListView,
    PostDetailView,
    postCreateView,
    postUpdateView,
    postDeleteView,
    UserPostListView
)# this will allow us to import the PostListView class that we created in the views.py file, so that we can use it to display a list of posts on the home page. it will also allow us to use pagination to limit the number of posts that are displayed on each page, and it will also allow us to use a template to display the posts in a more organized and visually appealing way.
from blogApp import views # we can uuse . instead of blogApp

urlpatterns = [
    path('', PostListView.as_view(), name="blog-home" ),
    path('post/<int:pk>/', PostDetailView.as_view(), name="post-detail" ),
    path('post/new/', postCreateView.as_view(), name="post-create" ), 
    path('post/<int:pk>/update/', postUpdateView.as_view(), name="post-update" ),
    path('post/<int:pk>/delete/', postDeleteView.as_view(), name="post-delete" ),
    path('user/<str:username>/', UserPostListView.as_view(), name="user-posts" ),
    path('about/', views.about, name="blog-about" ),
   
]


    
