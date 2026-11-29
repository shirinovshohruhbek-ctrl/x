from django import forms
from .models import Video, Photos, Audios


class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['matn', 'video']


class PhotosForm(forms.ModelForm):
    class Meta:
        model = Photos
        fields = ['matn', 'photo']


class AudiosForm(forms.ModelForm):
    class Meta:
        model = Audios
        fields = ['matn', 'audio']