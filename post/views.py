from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import AudiosForm, PhotosForm, VideoForm
from .models import Audios, Photos, Video


class HomeView(View):
    def get(self, request):
        return render(request, template_name='home.html')


# --- VIDEO ---
class VideoListView(View):
    def get(self, request):
        videos = Video.objects.all()
        return render(
            request,
            template_name='video/videos.html',
            context={'videos': videos},
        )


class VideoDetailView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(
            request,
            template_name='video/detail_video.html',
            context={'video': video},
        )


class VideoCreateView(LoginRequiredMixin, View):
    def get(self, request):
        form = VideoForm()
        return render(
            request,
            template_name='video/create_video.html',
            context={'form': form},
        )

    def post(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('videos')
        return render(
            request,
            template_name='video/create_video.html',
            context={'form': form},
        )


class VideoDeleteView(LoginRequiredMixin, View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(
            request,
            template_name='video/delete_video.html',
            context={'video': video},
        )

    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        video.delete()
        return redirect('videos')


class UpdateVideoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        form = VideoForm(instance=video)

        return render(request, 'video/update_video.html', {
            'form': form,
            'video': video,
        })

    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)

        print("FILES:", request.FILES)
        print("POST:", request.POST)

        form = VideoForm(
            request.POST,
            request.FILES,
            instance=video
        )

        if form.is_valid():
            form.save()
            return redirect('videos')

        print(form.errors)

        return render(request, 'video/update_video.html', {
            'form': form,
            'video': video,
        })
# --- PHOTO ---
class PhotoListView(View):
    def get(self, request):
        photos = Photos.objects.all()
        return render(
            request,
            template_name='photo/photos.html',
            context={'photos': photos},
        )


class PhotoDetailView(View):
    def get(self, request, pk):
        photo = get_object_or_404(Photos, pk=pk)
        return render(
            request,
            template_name='photo/detail_photo.html',
            context={'photo': photo},
        )


class PhotosCreateView(LoginRequiredMixin, View):
    def get(self, request):
        form = PhotosForm()
        return render(
            request,
            template_name='photo/create_photos.html',
            context={'form': form},
        )

    def post(self, request):
        form = PhotosForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('photos')
        return render(
            request,
            template_name='photo/create_photos.html',
            context={'form': form},
        )


class PhotoDeleteView(LoginRequiredMixin, View):
    def get(self, request, pk):
        photo = get_object_or_404(Photos, pk=pk)
        return render(
            request,
            template_name='photo/delete_photo.html',
            context={'photo': photo},
        )

    def post(self, request, pk):
        photo = get_object_or_404(Photos, pk=pk)
        photo.delete()
        return redirect('photos')


class UpdatePhotoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        photo = get_object_or_404(Photos, pk=pk)
        form = PhotosForm(instance=photo)

        return render(request, 'photo/update_photo.html', {
            'form': form,
            'photo': photo,
        })

    def post(self, request, pk):
        photo = get_object_or_404(Photos, pk=pk)

        print("FILES:", request.FILES)
        print("POST:", request.POST)

        form = PhotosForm(
            request.POST,
            request.FILES,
            instance=photo
        )

        if form.is_valid():
            form.save()
            return redirect('photos')

        print(form.errors)

        return render(request, 'photo/update_photo.html', {
            'form': form,
            'photo': photo,
        })
# --- AUDIO ---
class AudioListView(View):
    def get(self, request):
        audios = Audios.objects.all()
        return render(
            request,
            template_name='audio/audio.html',
            context={'audios': audios},
        )


class AudioDetailView(View):
    def get(self, request, pk):
        audio = get_object_or_404(Audios, pk=pk)
        return render(
            request,
            template_name='audio/detail_audio.html',
            context={'audio': audio},
        )


class AudioCreateView(LoginRequiredMixin, View):
    def get(self, request):
        form = AudiosForm()
        return render(
            request,
            template_name='audio/create_audio.html',
            context={'form': form},
        )

    def post(self, request):
        form = AudiosForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audios')
        return render(
            request,
            template_name='audio/create_audio.html',
            context={'form': form},
        )


class AudioDeleteView(LoginRequiredMixin, View):
    def get(self, request, pk):
        audio = get_object_or_404(Audios, pk=pk)
        return render(
            request,
            template_name='audio/delete_audio.html',
            context={'audio': audio},
        )

    def post(self, request, pk):
        audio = get_object_or_404(Audios, pk=pk)
        audio.delete()
        return redirect('audios')


class UpdateAudioView(LoginRequiredMixin, View):
    def get(self, request, pk):
        audio = get_object_or_404(Audios, pk=pk)
        form = AudiosForm(instance=audio)

        return render(request, 'audio/update_audio.html', {
            'form': form,
            'audio': audio,
        })

    def post(self, request, pk):
        audio = get_object_or_404(Audios, pk=pk)

        print("FILES:", request.FILES)
        print("POST:", request.POST)

        form = AudiosForm(
            request.POST,
            request.FILES,
            instance=audio
        )

        if form.is_valid():
            form.save()
            return redirect('audios')

        print(form.errors)

        return render(request, 'audio/update_audio.html', {
            'form': form,
            'audio': audio,
        })