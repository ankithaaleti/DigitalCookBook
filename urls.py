from django.urls import path
from . import views
urlpatterns=[path('addrecipe/',views.AddRecipe.as_view()),
             path('viewrecipe/',views.ViewRecipe.as_view()),

             ]