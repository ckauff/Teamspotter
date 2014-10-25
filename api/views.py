"""The views for the api app."""

from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie

from rest_framework.views import APIView
from rest_framework.response import Response
import myPubMedQueryForD3js


@ensure_csrf_cookie
def home(request):
    """The home view."""
    return render(request, 'home.html')


class GetVisualizationData(APIView):
    """Get the visualization data."""

    def post(self, request):
        records = list(request.DATA)
        myjsonAU = myPubMedQueryForD3js.computeTeamLeaderGraph(records)
        return Response(myjsonAU)
