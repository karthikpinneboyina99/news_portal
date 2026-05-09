from django.urls import path

from . import views
from .views import allnews,newsdetail,addnews,updatenews,deletenews

urlpatterns = [
    path('',views.allnews,name='allnews'),
    path('news/<int:pk>',views.newsdetail,name ='news'),
    path('addnews/',views.addnews,name ='addnews'),
    path('updatenews/<int:pk>',views.updatenews,name ='updatenews'),
    path('deletenews/<int:pk>',views.deletenews,name='deletenews'),
    path('search/',views.searchbar,name='search'),
    path('tech/',views.Tech,name='Tech'),
    path('sports/',views.Sports,name='sports'),
    path('entertainment/',views.entertainment,name='entertainment'),
    path('health/',views.health,name='health'),
    path('business/', views.Business, name='Business'),
    path('lifestyle/', views.Lifestyle, name='lifestyle'),
    path('politics/', views.Politics, name='politics'),

]

