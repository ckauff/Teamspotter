"""Urls for the api app."""

from django.conf.urls import patterns, url

from .views import home

urlpatterns = patterns(
    '',
    url(r'', home, name='home'),
)
