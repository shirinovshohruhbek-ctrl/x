from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from .views import (
    HomeView,
    VideoListView, VideoDetailView, VideoCreateView, VideoDeleteView, UpdateVideoView,
    PhotoListView, PhotoDetailView, PhotosCreateView, PhotoDeleteView, UpdatePhotoView,
    AudioListView, AudioDetailView, AudioCreateView, AudioDeleteView, UpdateAudioView,
)

urlpatterns = [
    path('login/', LoginView.as_view(template_name='login.html', redirect_authenticated_user=True), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(), name='home'),

    path('video/', VideoListView.as_view(), name='videos'),
    path('video/<int:pk>/', VideoDetailView.as_view(), name='detail_video'),
    path('video/create/', VideoCreateView.as_view(), name='create_video'),
    path('video/<int:pk>/delete/', VideoDeleteView.as_view(), name='delete_video'),
    path('video/<int:pk>/update/', UpdateVideoView.as_view(), name='update_video'),

    path('photo/', PhotoListView.as_view(), name='photos'),
    path('photo/<int:pk>/', PhotoDetailView.as_view(), name='detail_photo'),
    path('photo/create/', PhotosCreateView.as_view(), name='create_photo'),
    path('photo/<int:pk>/delete/', PhotoDeleteView.as_view(), name='delete_photo'),
    path('photo/<int:pk>/update/', UpdatePhotoView.as_view(), name='update_photo'),

    path('audio/', AudioListView.as_view(), name='audios'),
    path('audio/<int:pk>/', AudioDetailView.as_view(), name='detail_audio'),
    path('audio/create/', AudioCreateView.as_view(), name='create_audio'),
    path('audio/<int:pk>/delete/', AudioDeleteView.as_view(), name='delete_audio'),
    path('audio/<int:pk>/update/', UpdateAudioView.as_view(), name='update_audio'),
]