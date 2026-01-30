from django.urls import path
from . import views

app_name = 'user'

urlpatterns = [
    path('', views.UserListView.as_view(), name='list'),
    path('<str:username>/', views.UserDetailView.as_view(), name='detail'),
]
