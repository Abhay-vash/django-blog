# this file will contain the models for our blog app, which will define the structure of our database.. it will do changes in the database and the user to the database when we create a new post. it will also allow us to associate a post with a user, so that we can keep track of who created each post.

# also run migrations after creating the model to create the corresponding table in the database.
# after running the migrations,it creates a new file in the migrations folder called 0001_initial.py which contains the code to create the Post table in the database. this file is generated automatically by Django when we run the makemigrations command. it contains the code to create the Post table with the fields that we defined in the Post model. it also contains the code to create a foreign key relationship between the Post table and the User table, so that we can associate a post with a user.


from django.db import models

from django.utils import timezone # this will allow us to use the timezone.now function to set the date when the post is created
from django.contrib.auth.models import User # this will allow us to use the built-in User model to associate a post with a user
from django.urls import reverse # this will allow us to use the reverse function to get the URL of the post detail page when we create a new post, so that we can redirect the user to the post detail page after creating a new post. it will also allow us to use the get_absolute_url method in the Post model to specify the URL of the post detail page for each post, so that we can use that URL in the template to link to the post detail page for each post.

class Post(models.Model):
    title = models.CharField(max_length=100) #this will allow us to write a title for the post with a maximum length of 100 characters

    content = models.TextField() #this will allow us to write a long content for the post

    date_posted = models.DateField(default=timezone.now) #this will automatically set the date when the post is created

    author = models.ForeignKey(User, on_delete=models.CASCADE) #the first argument is the model that we want to associate with, in this case the User model, and the second argument is the on_delete parameter which will specify what should happen when the user is deleted, in this case we want to delete all the posts associated with that user


    def __str__(self):
        return self.title #this will return the title of the post when we print the post object, this is useful for debugging and for displaying the post in the admin panel
    
    def get_absolute_url(self):
        return reverse('post-detail', kwargs={'pk': self.pk}) # this will return the URL of the post detail page for each post, so that we can use that URL in the template to link to the post detail page for each post. it will use the reverse function to get the URL of the post detail page, and it will pass the primary key of the post as a keyword argument to the reverse function, so that it can generate the correct URL for each post. 
    

# also register the Post model in the admin.py file so that we can manage the posts from the admin panel. to do this, we need to import the Post model in the admin.py file and then register it using the admin.site.register() function. this will allow us to create, edit and delete posts from the admin panel.