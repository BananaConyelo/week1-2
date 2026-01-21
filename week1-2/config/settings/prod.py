from .base import *

DEBUG = False
ALLOWED_HOSTS = ['jessiemompero123@gmail.com']
DATABASES = {
    'default' : {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME' : 'e-commerce',
        'USERS' : 'jessie',
        'PASSWORD' : 'mompero',
        'HOST': 'localhost',
        'POST' : '5432'
    }
}