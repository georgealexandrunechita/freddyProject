from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import PermissionRequiredMixin, LoginRequiredMixin
from django.views.generic import UpdateView, DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from django.http import HttpResponseRedirect

from .models import Animatronic
from .forms import AnimatronicForm


# -----------------------
# List of Animatronic
# -----------------------
def animatronic_list(request):
    animatronics = Animatronic.objects.all()
    return render(request, 'freddyapp/animatronic_list.html', {
        'animatronics': animatronics,
    })


# -----------------------
# Animatronic`s Detail
# -----------------------
@login_required
def animatronic_view(request, pk):
    animatronic = get_object_or_404(Animatronic, pk=pk)
    return render(request, 'freddyapp/animatronic_detail.html', {
        'animatronic': animatronic,
    })


# -----------------------
# Create Animatronic
# -----------------------
@permission_required('freddyapp.add_animatronic')
def animatronic_new(request):
    if request.method == 'POST':
        form = AnimatronicForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('animatronic_list')
    else:
        form = AnimatronicForm()
    return render(request, 'freddyapp/animatronic_form.html', {
        'form': form,
        'title': 'New animatronic',
    })


# -----------------------
# Edit Animatronic
# -----------------------
class AnimatronicUpdate(PermissionRequiredMixin, LoginRequiredMixin, UpdateView):
    model = Animatronic
    form_class = AnimatronicForm
    template_name = 'freddyapp/animatronic_form.html'
    permission_required = 'freddyapp.change_animatronic'
    success_url = reverse_lazy('animatronic_list')


# -----------------------
# Delete Animatronic
# -----------------------
class AnimatronicDelete(PermissionRequiredMixin, LoginRequiredMixin, DeleteView):
    model = Animatronic
    template_name = 'freddyapp/animatronic_confirm_delete.html'
    permission_required = 'freddyapp.delete_animatronic'
    success_url = reverse_lazy('animatronic_list')


# -----------------------
# User `s Register`
# -----------------------
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # Add to Client group by default
            client_group, created = Group.objects.get_or_create(name='Client')
            user.groups.add(client_group)

            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'freddyapp/register.html', {'form': form})


# -----------------------
# THEME DARK / CLEAR COOKIES
# -----------------------
def set_dark_theme(request):
    response = HttpResponseRedirect(reverse_lazy('animatronic_list'))
    response.set_cookie('theme', 'dark')
    return response


def clear_cookies(request):
    response = HttpResponseRedirect(reverse_lazy('animatronic_list'))
    response.delete_cookie('theme')
    return response
