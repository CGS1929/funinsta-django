from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/new/', views.create_post, name='post-create'),
    path('post/<int:pk>/update/', views.update_post, name='post-update'),
    path('post/<int:pk>/delete/', views.delete_post, name='post-delete'),
    path('post/<int:pk>/like/', views.like_post, name='post-like'),
    path('post/<int:pk>/comment/', views.add_comment, name='add-comment'),
    path('profile/edit/', views.edit_profile, name='edit-profile'),
    path('profile/<str:username>/', views.user_profile, name='user-profile'),
    path('profile/<str:username>/follow/', views.follow_user, name='follow-user'),
    path('search/', views.search_users, name='search-users'),
    path('search-ajax/', views.search_users_json, name='search-json'),
    
]