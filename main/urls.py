from django.urls import path
from .views import ProfileView, ProfileEditView, index

app_name = 'main'

urlpatterns = [
    path('', index, name='index'),
    path('profile/<int:pk>/', ProfileView.as_view(), name='profile'),
    path('profile/edit/<int:pk>/', ProfileEditView.as_view(), name='edit_profile'),
]
