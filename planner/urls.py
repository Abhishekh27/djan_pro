from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('result/<int:plan_id>/', views.result, name='result'),
    path('history/', views.history, name='history'),
]
