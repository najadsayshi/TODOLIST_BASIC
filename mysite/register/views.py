from django.shortcuts import render
from .forms import RegisterForms
# Create your views here.
def register(response):

    if response.method=="POST":

        form = RegisterForms(response.POST)

        if form.is_valid():
            form.save()
        print("done")

    else:
        form = RegisterForms()

    return render(response,"register/register.html",{"form":form})

