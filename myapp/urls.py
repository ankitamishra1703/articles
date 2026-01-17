from django.urls import path
from .import views

urlpatterns =[
    path('',views.home,name='home'),
    path('rhyme/',views.rhyme,name='rhyme'),
    path('stories/',views.stories, name='stories'), 
    path('jokes/',views.jokes, name='jokes'),
    path('songs/',views.songs, name='songs'),
]