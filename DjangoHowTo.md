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

