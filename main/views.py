from django.shortcuts import render, get_object_or_404
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorators
from django.views.generic.edit import UpdateView
from .models import UserProfile

def index(request):
    context = {
        'user': request.user if request.user.is_authenticated else None,
    }
    return render(request, 'home.html', context)

class ProfileView(View):
    @method_decorator(login_required)
    def get(self, request, pk):
        profile = get_object_or_404(UserProfile, pk=pk)
        return render(request, 'profile/profile.html', {'profile': profile})

class ProfileEditView(UpdateView):
    model = UserProfile
    fields = ['name', 'bio', 'birth_date', 'location', 'picture', 'job_status']
    template_name = 'profile/profile_edit.html'
    success_url = '/'  # Redirect to homepage after edit
