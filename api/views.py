"""The views for the api app."""

from django.shortcuts import render


def home(request):
    """The home view."""
    return render(request, 'home.html')
