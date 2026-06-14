from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView

urlpatterns = [
    # ✅ Root open karo to login page aayega
    path(
        '',
        LoginView.as_view(
            template_name='admin/login.html',
            redirect_authenticated_user=True
        ),
        name='root_login'
    ),

    # ✅ Login ke baad dashboard
    path('login/', LoginView.as_view(
        template_name='admin/login.html',
        redirect_authenticated_user=True
    ), name='login'),

    # ✅ Normal Django admin same rahega
    path('admin/', admin.site.urls),

    path('api/', include('users.urls')),
    path('api/', include('content.urls')),
    path('api/dashboard/', include('dashboard.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)