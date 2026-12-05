"""
URL configuration for tasks_tracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.conf.urls.static import static
from django.urls import include, path

from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path(
        'accounts/register/',
        CreateView.as_view(
            template_name='registration/register.html',
            form_class=UserCreationForm,
            success_url=reverse_lazy('login'),
        ),
        name='register',
    ),
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(template_name='registration/login.html'),
        name='login',
    ),
    path('', include('tasks_app.urls')),  # Include the URLs from the tasks_app
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

