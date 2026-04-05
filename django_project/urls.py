"""
URL configuration for django_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from users import views as users_views
from django.conf.urls.static import static
from django.conf import settings

from django.contrib.auth import views as auth_views # this will allow us to use the built-in authentication views that Django provides, such as the login and logout views, which we can use to handle user authentication in our application. we will use the auth_views to create a login view that will allow users to log in to their accounts, and a logout view that will allow users to log out of their accounts. we will also use the auth_views to create a password reset view that will allow users to reset their passwords if they forget them.

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',users_views.register,name='register'),

    path('login/',auth_views.LoginView.as_view(template_name='users/login.html'),name='login'),# this will create a login view that will allow users to log in to their accounts. the LoginView is a built-in view that Django provides, and it will handle the logic for logging in users, such as checking the username and password, and redirecting users to the appropriate page after they log in. we can customize the LoginView by passing in additional parameters, such as the template name that we want to use for the login page, and the success URL that we want to redirect users to after they log in successfully.

    path('logout/',auth_views.LogoutView.as_view(template_name='users/logout.html'),name='logout'), # this will create a logout view that will allow users to log out of their accounts. the LogoutView is a built-in view that Django provides, and it will handle the logic for logging out users, such as clearing the session data and redirecting users to the appropriate page after they log out. we can customize the LogoutView by passing in additional parameters, such as the template name that we want to use for the logout page, and the next page that we want to redirect users to after they log out successfully.

    path('profile/',users_views.profile,name='profile'),

    path('password-reset/',
         auth_views.PasswordResetView.as_view(template_name='users/password_reset.html'),
         name='password_reset'),
        # this will create a password reset view that will allow users to reset their passwords if they forget them. the PasswordResetView is a built-in view that Django provides, and it will handle the logic for resetting passwords, such as sending a password reset email to the user, and allowing the user to enter a new password. we can customize the PasswordResetView by passing in additional parameters, such as the template name that we want to use for the password reset page, and the success URL that we want to redirect users to after they submit the password reset form successfully.

    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'),
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/',
     auth_views.PasswordResetConfirmView.as_view(template_name='users/password_reset_confirm.html'),
     name='password_reset_confirm'),

    path('password-reset-complete/',
     auth_views.PasswordResetCompleteView.as_view(template_name='users/password_reset_complete.html'),
     name='password_reset_complete'),

    path('', include('blogApp.urls')),
    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)