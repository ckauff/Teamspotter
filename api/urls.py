"""Urls for the api app."""

from django.conf.urls import patterns, url

from .views import (
    home,
    _login,
    _logout,
    GetVisualizationData,
)

urlpatterns = patterns(
    '',
    url(r'get_visualization_data/$', GetVisualizationData.as_view()),
    url(r'^login/$', _login, name='login'),
    url(r'^logout/$', _logout, name='logout'),
    url(r'^$', home, name='home'),
)
