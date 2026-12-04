from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from .views import (
    HomeView,
    VideoListView,
    VideoCreateView,
    PhotoListView,
    PhotosCreateView,
    AudioListView,
    AudioCreateView,
)

urlpatterns = [
    path('login/', LoginView.as_view(template_name='login.html', redirect_authenticated_user=True), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(), name='home'),
    path('video/', VideoListView.as_view(), name='videos'),
    path('video/create/', VideoCreateView.as_view(), name='create_video'),


    path('photo/', PhotoListView.as_view(), name='photos'),
    path('photo/create/', PhotosCreateView.as_view(), name='create_photo'),


    path('audio/', AudioListView.as_view(), name='audios'),
    path('audio/create/', AudioCreateView.as_view(), name='create_audio'),
]