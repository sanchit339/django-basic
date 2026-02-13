Started with Creating the virtual Environment first
- python -m venv mvenv
- source venv/bin/activate
- pip install django latest version

- Pip freeze for checking what all packages u have in the virtual env

- Create the very basic Project 
    - django-admin startproject <Project Name>
    - cd <Project Name>
    - we will have a similar name dir with ```asgi , settings , urls , wsgi```
    - outside the dir there will be ```manage.py``` file 

- 2nd Part 

- Everything inside the Django is in the form of Application
- User / Blog / (<- if suppose the example is blogging app >)
    - there will the user and they will have the blogs
- to Create those app
- python manage.py startapp <app Name>

- 3rd Part 
- to run the project 
- ```python manage.py runserver```
- ```Note``` - As you might have created any app it's Important to add the app Inside the  ```setting.py``` of the root app folder inside the ```Installed_APPS``` array.
- Once added run ```python manage.py migrate``` to apply the migration 
- create the SuperUser to the application 
    - ```python manage.py createsuperuser```
- Adding Super user will give u the access of the admin pannel of the application
- In the ```admin.py``` file of all the apps u build register the model u build in the app 
- python manage.py makemigrations <app name> -> ```python manage.py migrate```
- suppose u have Student model in the model.py folder then register it inside the admin.py file [No Migrations required here]


- Part 4 
### Working with the views
- import the model first of any application u are working with 
- Inside the root app's url file add the url of that app and give which '/' path will be redirected to this app
    - using the path('/anyPath' , include('blogs.urls'))
    - copy same to the app's url file and adjust is according to that app only and then import the views to work with 

- Part 5 
### Welcome to djangoRestFramework
- pip install djangorestframework
- add it to the installed apps 
- Serialization and DeSerialization is used here
    - Serialization : 
        - Transforming the Complex object to the Python Dictionary (Currently)
        - And then redering it to the json 
    - DeSerialization : 
        - We get the data in json to converting it into python native datatype and saving it as the object in the DB here we do DeSerialization [Python Object - Complex Datatype <- saved to the DB]

- Serializers : 
    - 2 Different type's are present as per the official webiste 
    - i. serializer.Serializer ii. serializer.ModelSerializer
- Views: 
    - Views has the logic 
    - i. Class Based views - Using the APIView - Passed inside the class - [Generic views , Mixins , Concrete view classes , ViewSets]
    - ii. Function based views - using the decortor @api_view() - over the function
- Accessing the API :
    - DRF Browsable API
    - POSTMAN
    - HTTPie - using the Termial /CMD
