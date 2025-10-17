This file is for me, to understand certain commmands and for what reasons were they used

Before starting using Django, be sure that you use virtual environment
# python -m venv .venv
Activate
# source ~/code/djangotutorial/.venv/bin/activate

#### PART 1

# $ django-admin startproject mysite djangotutorial 
inside your dir <djangotutorial> creates a new dir <mysite>, making it your MainPage 

Boot your project
# $ python manage.py runserver [addrport]
(it runs on the http://127.0.0.1:8000/ address)


Create an app for your project
# $ python manage.py startapp polls
(This is more like an another branch for the same project, perhaps it helps to not overcomplicate)

#### PART 2
As I see it, models file and migrations dir are build automatically for app, but not for <mysite>. Does it have some principle?


# Three-step guide to making model changes:
Change your models (in models.py).

Run "python manage.py makemigrations" to create migrations for those changes

Run "python manage.py migrate" to apply those changes to the database.


# Creating an admin user
python manage.py createsuperuser

pass 1*8zcxcxzvds
