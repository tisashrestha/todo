from django.db import models


# if there is any change in models.py, run following
# python manage.py makemigrations
# python manage.py migrate

# Create your models here.


# create table todo(id int primary key autoincrement, title varchar(200) not null)
# id inbuilt huncha, so no need id autoincrement just make title in todo class

class Todo(models.Model):
    title = models.CharField(max_length=200)   # varchar, char

    
    def __str__(self):
        return self.title