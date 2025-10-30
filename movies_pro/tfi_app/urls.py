from django.urls import path
from . import views 

urlpatterns = [
    path("select1/",view=views.First),
    path("select2/",view=views.Second),
    path("select3/",view=views.Third),
    path("select4/",view=views.Fourth),
    path("select5/",view=views.Fifth)
    
]
    