"""Urls for the api app."""

from django.conf.urls import patterns, url

from .views import (
    home,
    GetVisualizationData,
)

urlpatterns = patterns(
    '',
    url(r'get_visualization_data/$', GetVisualizationData.as_view()),
    url(r'^$', home, name='home'),
)
