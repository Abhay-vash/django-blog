from django.shortcuts import get_object_or_404, render
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin # this will allow us to use the LoginRequiredMixin class to restrict access to the post creation view, so that only logged in users can create new posts. it will also allow us to redirect the user to the login page if they are not logged in when they try to access the post creation view.
from django.http import HttpResponse
from httpx import delete
from django.contrib.auth.models import User # this will allow us to import the User model that is built into Django, so that we can use it to query the database and get the user objects that we need to display the posts on the user post list page. it will also allow us to use the User model to create new users and save them to the database when we register new users.

from .models import Post # this will allow us to import the Post model that we created in the models.py file, so that we can use it to query the database and get the posts that we want to display on the home page. it will also allow us to create new posts and save them to the database when we create a new post.

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    
) # this will allow us to create a class-based view that will display a list of posts on the home page. it will also allow us to use pagination to limit the number of posts that are displayed on each page, and it will also allow us to use a template to display the posts in a more organized and visually appealing way.

def home(request):
    context={
        'posts': Post.objects.all() # this will get all the posts from the database and pass them to the template as a context variable called posts, so that we can display them on the home page. it will return a queryset of all the posts in the database, which we can then iterate over in the template to display each post.
        
    }
    return render(request,'blogApp/home.html',context)

class PostListView(ListView):
    model = Post # this will specify that we want to use the Post model to query the database and get the posts that we want to display on the home page. it will also allow us to use the fields of the Post model in the template to display the post's title, content, author, and date posted.  

    # <app>/<model>_<viewtype>.html # this is the default template name that the ListView will look for when we use it to display the posts on the home page. it will look for a template called post_list.html in the blog App/templates/blogApp directory, and it will use that template to render the posts on the home page. we can also specify a custom template name if we want to use a different template to display the posts on the home page, and we can do that by setting the template_name attribute of the PostListView class to the name of the template that we want to use. in this case, we will set the template_name attribute to 'blogApp/home.html', so that it will look for a template called home.html in the blogApp/templates/blogApp directory, and it will use that template to render the posts on the home page.

    template_name = 'blogApp/home.html' # this will specify the template that we want to use to display the posts on the home page. it will look for a template called home.html in the blogApp/templates/blogApp directory, and it will use that template to render the posts on the home page.
    context_object_name = 'posts' # this will specify the name of the context variable that we want to use to pass the posts to the template. it will allow us to use the variable name posts in the template to access the queryset of posts that we get from the database, and it will allow us to iterate over that queryset in the template to display each post.

    ordering = ['-id'] # this will specify the ordering of the posts that we get from the database. it will order the posts by the date posted field in descending order, so that the most recent posts are displayed first on the home page.

    paginate_by=2 # this will specify the number of posts that we want to display on each page of the home page. it will limit the number of posts that are displayed on each page to 2, and it will allow us to use pagination to navigate between the different pages of posts on the home page.

class PostDetailView(DetailView):
    model = Post # this will specify that we want to use the Post model to query the database and get the post that we want to display on the post detail page. it will also allow us to use the fields of the Post model in the template to display the post's title, content, author, and date posted.

class UserPostListView(ListView):
    model = Post # this will specify that we want to use the Post model to query the database and get the posts that we want to display on the user post list page. it will also allow us to use the fields of the Post model in the template to display the post's title, content, author, and date posted.

    template_name = 'blogApp/user_posts.html' # this will specify the template that we want to use to display the posts on the user post list page. it will look for a template called user_posts.html in the blogApp/templates/blogApp directory, and it will use that template to render the posts on the user post list page.
    context_object_name = 'posts' # this will specify the name of the context variable that we want to use to pass the posts to the template. it will allow us to use the variable name posts in the template to access the queryset of posts that we get from the database, and it will allow us to iterate over that queryset in the template to display each post.

    paginate_by=2 # this will specify the number of posts that we want to display on each page of the user post list page. it will limit the number of posts that are displayed on each page to 2, and it will allow us to use pagination to navigate between the different pages of posts on the user post list page.

    def get_queryset(self):
        user = get_object_or_404(User, username=self.kwargs.get('username')) # this will get the user object from the database based on the username that is passed in as a URL parameter. it will look for a user with a username that matches the value of self.kwargs.get('username'), and if it finds a matching user, it will return that user object. if it does not find a matching user, it will raise a 404 error.

        return Post.objects.filter(author=user).order_by('-date_posted') # this will return a queryset of posts that are authored by the user that we got from the database in the previous line. it will filter the posts based on the author field, and it will order them by date posted in descending order, so that the most recent posts are displayed first on the user post list page.
    
class postCreateView(LoginRequiredMixin,CreateView):
    model = Post
    fields = ['title', 'content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
class postUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Post
    fields = ['title', 'content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False
    
class postDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Post
    success_url = '/' # this will specify the URL that we want to redirect the user to after they delete a post. it will redirect the user to the home page after they delete a post.

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False

def about(request):
    return render(request,'blogApp/about.html')

