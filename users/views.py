from multiprocessing import context
from urllib import request

from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm # this will allow us to use the built-in user creation form that Django provides, which we can use to create new users and save them to the database when we create a new user.
from django.contrib import messages # this will allow us to use the built-in messages framework that Django provides, which we can use to display success messages when a user is successfully registered, or error messages when there is an error in the registration process.

from django.contrib.auth.decorators import login_required
from huggingface_hub import User

from .models import Profile # this will allow us to use the built-in login_required decorator that Django provides, which we can use to restrict access to certain views to only authenticated users, which means that if a user tries to access a view that is decorated with @login_required without being logged in, they will be redirected to the login page.

from .forms import UserRegisterForm,UserUpdateForm,ProfileUpdateForm # this will allow us to import the forms that we created in the forms.py file, so that we can use them to create custom forms for user registration, update, and profile management.



def register(request):
    if request.method == 'POST': # this will check if the request method is POST, which means that the user has submitted the registration form, so we can process the form data and create a new user.
        form = UserRegisterForm(request.POST) # this will create a new instance of the UserCreationForm and pass the form data that the user submitted in the request.POST dictionary, so that we can validate the form data and create a new user if the form is valid.

        if form.is_valid():
            form.save() # this will save the new user to the database if the form is valid, which means that the user has successfully registered and we can create a new user account for them in the database.

            username=form.cleaned_data.get('username') # this will get the username from the form data that the user submitted, so that we can use it to display a success message when the user is successfully registered.

            messages.success(request,f'your account has been created for {username}!') # this will display a success message that says "account created for <username>" when the user is successfully registered, where <username> is the username that the user submitted in the registration form.

            return redirect('login') # this will redirect the user to the login page after they have successfully registered, so that they can log in to their new account. we can customize the redirect URL by setting it to the name of the URL pattern that we want to redirect users to after they register successfully. in this case, we are setting it to 'login', which is the name of the URL pattern for the login page of our application.
            
    else:
        form = UserRegisterForm()
    return render(request,'users/register.html',{'form':form})
@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        print(request.FILES)
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            
            messages.success(request, f'Your account has been updated successfully!')
            return redirect('profile')
            

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }

    return render(request, 'users/profile.html', context)