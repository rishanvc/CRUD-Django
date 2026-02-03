from django.urls import path
from . import views

urlpatterns = [
    
    path('home/', views.admin_home, name='admin_home'),
    path('users/', views.user_list, name='user_list'),
    path('add-user/', views.add_user, name='add_user'),
    path('edit-user/<int:id>/', views.edit_user, name='edit_user'),
    path('delete-user/<int:id>/', views.delete_user, name='delete_user'),
    path('logout/', views.logout_view, name='admin_logout'),
]
