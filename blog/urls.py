from django.urls import path
from blog import views

urlpatterns = [
    path('articles/', views.render_articles, name='articles'),
]