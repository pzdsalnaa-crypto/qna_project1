from django.urls import path
from . import views

urlpatterns = [
    path('', views.question_list, name='question_list'),
    path('ask/', views.ask_question, name='ask_question'),
    path('answer/<int:question_id>/', views.add_answer, name='add_answer'),
    path('question/<int:pk>/', views.question_detail, name='question_detail'),
]