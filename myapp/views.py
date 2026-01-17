from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def rhyme(request):
    return render(request,'rhyme.html')

def stories(request):
    return render(request,'stories.html')

def jokes(request):
    return render(request,'jokes.html')

def songs(request):
    return render(request,'songs.html')