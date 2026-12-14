from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request,'about.html')

def projects(request):
    return render(request,'projects.html')

def contact(request):
    return render (request,'contact.html')


def education(request):
    return render(request,'education.html')
def skills(request):
    return render(request,'skills.html')
def certificates(request):
    return render(request,'certificates.html')
    
from django.shortcuts import render, redirect
from app.forms import *


from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def home(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('home')

    else:
        form = ContactForm()

    return render(request, 'home.html', {'form': form})








from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('home')

    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})

