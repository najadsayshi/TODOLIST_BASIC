from django.contrib import admin

from .models import ToDoList,items
# Register your models here.

admin.site.register(ToDoList)
admin.site.register(items)