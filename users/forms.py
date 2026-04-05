from django import forms
from django.contrib.auth.models import User # this will allow us to use the built-in
from django.contrib.auth.forms import UserCreationForm # this will allow us to use the built-in user creation form that Django provides, which we can use to create new users and save them to the database when we create a new user.  

from.models import Profile # this will allow us to import the Profile model that we created in the models.py file, which we will use to create a form for updating the user's profile information, such as their profile picture and bio. the Profile model is a one-to-one relationship with the User model, which means that each user will have one profile and each profile will be associated with one user. we will use the Profile model to store additional information about the user that is not included in the built-in User model, such as their profile picture and bio.


class UserRegisterForm(UserCreationForm): # this will create a new form class called UserRegisterForm that inherits from the built-in UserCreationForm, which means that it will have all the fields and functionality of the UserCreationForm, but we can also add our own custom fields and functionality to it if we want to.

    email=forms.EmailField() # this will add an email field to the registration form, which will allow users to enter their email address when they register for an account on the website. the EmailField is a built-in field type in Django that provides validation for email addresses, so it will ensure that the user enters a valid email address when they fill out the registration form.

    class Meta: # this will create a new inner class called Meta that will contain the metadata for the UserRegisterForm, which will tell Django which model to use for the form and which fields to include in the form.
        
        model = User # this will tell Django to use the built-in User model for the form, which means that when we save the form, it will create a new user in the database using the User model.

        fields = ['username','email','password1','password2'] # this will tell Django which fields to include in the form, which means that when we render the form in the template, it will only include these fields and not any other fields from the User model. the 'password1' and 'password2' fields are required by the UserCreationForm to ensure that the user enters their password correctly and confirms it by entering it twice.


class UserUpdateForm(forms.ModelForm): # this will create a new form class called UserUpdateForm that inherits from the built-in ModelForm, which means that it will have all the fields and functionality of the ModelForm, but we can also add our own custom fields and functionality to it if we want to. this form will be used to update the user's information, such as their username and email address.

    email=forms.EmailField() # this will add an email field to the update form, which will allow users to enter their email address when they update their account information on the website. the EmailField is a built-in field type in Django that provides validation for email addresses, so it will ensure that the user enters a valid email address when they fill out the update form.

    class Meta: # this will create a new inner class called Meta that will contain the metadata for the UserUpdateForm, which will tell Django which model to use for the form and which fields to include in the form.
        model = User # this will tell Django to use the built-in User model for the form, which means that when we save the form, it will update the user's information in the database using the User model.

        fields = ['username','email'] # this will tell Django which fields to include in the form, which means that when we render the form in the template, it will only include these fields and not any other fields from the User model. we are only including the 'username' and 'email' fields because those are the only fields that we want users to be able to update when they update their account information on the website.


class ProfileUpdateForm(forms.ModelForm): # this will create a new form class called ProfileUpdateForm that inherits from the built-in ModelForm, which means that it will have all the fields and functionality of the ModelForm, but we can also add our own custom fields and functionality to it if we want to. this form will be used to update the user's profile information, such as their profile picture and bio.

    class Meta: # this will create a new inner class called Meta that will contain the metadata for the ProfileUpdateForm, which will tell Django which model to use for the form and which fields to include in the form.
        model = Profile # this will tell Django to use the Profile model for the form, which means that when we save the form, it will update the user's profile information in the database using the Profile model.

        fields = ['image'] # this will tell Django which fields to include in the form, which means that when we render the form in the template, it will only include these fields and not any other fields from the Profile model. we are only including the 'image' and 'bio' fields because those are the only fields that we want users to be able to update when they update their profile information on the website.