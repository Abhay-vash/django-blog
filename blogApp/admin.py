from django.contrib import admin
from .models import Post # this will allow us to import the Post model that we created in the models.py file, so that we can register it in the admin panel and manage the posts from there.

admin.site.register(Post) # this will register the Post model in the admin panel, so that we can create, edit and delete posts from there. it will create a new section in the admin panel called Posts where we can manage all the posts in the database.