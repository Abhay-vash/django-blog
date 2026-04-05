"""
WSGI config for django_project project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')

application = get_wsgi_application()

#  this file is used to deploy the django project on a web server. It is used to run the django project on a web server like gunicorn, uWSGI etc. It is also used to run the django project on a cloud platform like Heroku, AWS etc. 
#  we wont be changing this file for development purpose. We will be using this file for deployment purpose only.