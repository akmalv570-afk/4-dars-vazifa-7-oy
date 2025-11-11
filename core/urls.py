from . import views
from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView

urlpatterns = [
  path('',views.HomeView.as_view(),name='home'),
  path('login/',LoginView.as_view(template_name ='core/login.html'),name = "login"),
  path('logout/',LogoutView.as_view(),name = 'logout'),
  path('sing-up/',views.SingUpView.as_view(),name = 'sing-up'),
  path('secure/',views.SecureView.as_view(),name = 'secure'),
  path('posts/',views.PostListView.as_view(),name = 'posts'),
  path('post-create/',views.PostCreateView.as_view(),name = 'post-create'),
 
]
