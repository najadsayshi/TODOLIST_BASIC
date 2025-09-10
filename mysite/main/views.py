from django.shortcuts import render

from django.http import HttpResponse,HttpResponseRedirect
from .models import ToDoList,items
from .forms import CreateNewList
# Create your views here.



def index(response,id):
    ls = ToDoList.objects.get(id=id)

    if response.method == "POST":
        print(response.POST)

        if response.POST.get("save"):
            for item in ls.items_set.all():
                if response.POST.get("c"+str(item.id))=="clicked":
                    item.completed=True
                else:
                    item.completed=False
                item.save()
        elif response.POST.get("newItem"):
            text = response.POST.get("new")
            if len(text)>3:
                ls.items_set.create(text=text,completed=False)
                return HttpResponseRedirect("/%i" % ls.id)
            else:
                print("invalid")

    return render(response,'main/list.html' , {"ls":ls})


def home(response):
    return render(response,'main/home.html')


def create(response):

    
    if response.method == "POST":
        form = CreateNewList(response.POST)
        if form.is_valid():
            n = form.cleaned_data["name"]
            t = ToDoList(name=n)
            t.save()

        return HttpResponseRedirect("/%i" %t.id)

    else:
        form = CreateNewList()

    return render(response,'main/create.html', {"form":form})