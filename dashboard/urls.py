from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.login_user, name = 'login'),
    path('home/', views.home, name = "home"),

    path('customers/', views.customers, name = "dashboard-customers"),
    path('product/', views.product, name = "dashboard-product"),
    path('order/', views.order, name = "dashboard-order"),
    path('register/', views.register, name = "register"),
     
     path('login/', views.login_user, name = 'login'),
     path('logout/', views.logout_user, name = 'logout'),
    path('profile/', views.profile, name = 'profile'),
    path('profile/update/', views.profile_update, name = 'profile-update'),

]+ static( settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)  # for the media files