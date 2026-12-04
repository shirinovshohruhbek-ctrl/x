from django.shortcuts import redirect, render
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin


from .forms import AudiosForm, PhotosForm, VideoForm
from .models import Audios, Photos, Video


class HomeView(View):
    def get(self, request):
        return render(request, template_name='home.html')


# videolarga
class VideoListView(View):
    def get(self, request):
        videos = Video.objects.all()
        return render(
            request,
            template_name='video/videos.html',
            context={
                'videos': videos,
            },
        )


class VideoCreateView(LoginRequiredMixin,View):
    def get(self, request):
        form = VideoForm()
        return render(
            request,
            template_name='video/create_video.html',
            context={
                'form': form,
            },
        )

    def post(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('videos')
        return render(
            request,
            template_name='video/create_video.html',
            context={
                'form': form,
            },
        )


# rasmlarga
class PhotoListView(View):
    def get(self, request):
        photos = Photos.objects.all()
        return render(
            request,
            template_name='Photo/Photos.html',
            context={
                'photos': photos,
            },
        )


class PhotosCreateView(LoginRequiredMixin,View):
    def get(self, request):
        form = PhotosForm()
        return render(
            request,
            template_name='Photo/create_photos.html',
            context={
                'form': form,
            },
        )

    def post(self, request):
        form = PhotosForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('photos')
        return render(
            request,
            template_name='Photo/create_photos.html',
            context={
                'form': form,
            },
        )


# audiolarga
class AudioListView(View):
    def get(self, request):
        audios = Audios.objects.all()
        return render(
            request,
            template_name='audio/audio.html',
            context={
                'audios': audios,
            },
        )


class AudioCreateView(LoginRequiredMixin,View):
    def get(self, request):
        form = AudiosForm()
        return render(
            request,
            template_name='audio/create_audio.html',
            context={
                'form': form,
            },
        )

    def post(self, request):
        form = AudiosForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audios')
        return render(
            request,
            template_name='audio/create_audio.html',
            context={
                'form': form,
            },
        )