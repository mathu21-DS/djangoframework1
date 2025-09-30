<!-- To preview the content press Ctrl+Shift+V then a new fane opens -->

# Create and activate the virtual environment

Create and Activate a virtual environment 
- 1.1 Create the env. python -m venv venvname directory and it create the needed application to run pip install.
- 2.1 Navigate to the folder by "cd C:\Users\Margrethe\venvname\Scripts"
- 2.2. Add in the python interpreter by add: C:\Users\Margrethe\venvname\Scripts
- 3.1 Activate in the folder by the PowerShell ".\activate" . This is only for windows.
- 4.1 then run this file when having the virtual environment activated "python -m pip install -r requirements.txt or copy path"
- 5.1 then run to check that the packages have been installet: "pytohn -m pip list" because:
    - py → chooses global Python (not venv).
    - python inside venv → always uses the venv’s interpreter.
    - Always prefer python -m pip ... over calling pip directly.
- 6.1 To deactivate a virtual env by running "deactivate"


# Initiate with django

1. it is all happening in the terninal with the new created virtual environment activate.
2. Run "py -m pip install Django" to install django
3. Create a new folder 'django-admin startproject myproject' where the Django Framework is going to be located.
    - in the folder is manager.py and a folder with different python files.
4. run "py manage.py runserver" or "py manage.py runserver 8001" to run on a another port number. the http://127.0.0.1:8000 is the local host.
5. Clicl on the url and a new web browser open. It is here where everything are going to show up on. 
6. Click on the terminal and press ctrl+c which stops the server from running. 
7. Go to the url.py to create the paths and and create views.py connect url.py and views.py to each other .
8. Create the html files in a new template folder
9. Create a new folder static" in the first myproject folder and in it create a folder "css" in it style.css and write css codes.
10. in setting.py add "import os" and under the "STATIC_URL = 'static/'" add "STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')] "

# Apps & Templates
1. Run "py manage.py startapp posts" and a new folder "posts" is create with different python codes.
2. In the setting.py in the INSTALLED_APPS variable is "posts" added to the list.
3. then create a template folder in the posts folder and then in it create also a folder called posts.
4. Press "ctrl + ,"  and settings opens and write "emmet" in the research field and under Emmet: Select languages add Item: django-html and Value:html and the auto template in html code works.
5. Create layot.html and see that html code suggestions appear by writing !. 

# Models & Migrations: To run the App and create models into the sqlite
1. py manage.py runserver: to run the server on a webbrowswer
2. py manage.py migrate: it will apply all of those migrations from the built-in models that Django provided
3. py manage.py makemigrations: it will create migration for the post model and keep track of every models being created. see here the folder structure: posts\migrations\0001_initial.py, + Create model Post
4. if you run py manage.py migrate, then it add the new model to our database in sqlite

# Django ORM
1. run in the terminal to open shell: py manage shell
    then run this to interact with the posts model in the shell terminal and add My first post into the Post table in the database  
    >>> from posts.models import Post
    >>> p = Post()
    >>> p
    <Post: Post object (None)>
    >>> p.title = "My First Post!" 
    >>> p.save()
    >>> Post.objects.all()
    <QuerySet [<Post: Post object (1)>]>
    >>> p
    >>>exit()
2. then we are out of the shell terminal. 
