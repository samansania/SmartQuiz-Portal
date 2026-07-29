from django.urls import path
from . import views

urlpatterns = [

    path('',
         views.quiz_list,
         name='quiz_list'),

    path('add/',
         views.add_quiz,
         name='add_quiz'),

    path('add-question/',
         views.add_question,
         name='add_question'),

    path('start/<int:quiz_id>/',
         views.start_quiz,
         name='start_quiz'),
]