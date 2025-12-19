from django.contrib import admin
from django.urls import path, include
from users import views as user_views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Register Page
    path('register/', user_views.register, name='register'),
    
    # Login Page
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    
    # Logout Page
    path('logout/', user_views.logout_view, name='logout'),

    # Feed App URLs
    path('', include('feed.urls')),
]

# Media Files Setup
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)