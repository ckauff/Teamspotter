"""The views for the api app."""

from django.shortcuts import render, redirect
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import HttpResponseForbidden

from rest_framework.views import APIView
from rest_framework.response import Response
import myPubMedQueryForD3js


@login_required
@ensure_csrf_cookie
def home(request):
    """The home view."""
    return render(request, 'home.html')


@require_http_methods(["GET", "POST"])
def _login(request):
    """The login view."""
    if request.method == 'GET':
        return render(request, 'login.html')
    else:
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = User.objects.get(email=email)

        if not user:
            return HttpResponseForbidden("Authentication failed")

        user = authenticate(username=user.username, password=password)

        if user is not None:
            if user.is_active:
                login(request, user)

                return redirect('home')

        return HttpResponseForbidden("Authentication failed")


def _logout(request):
    """The logout view."""
    logout(request)
    return redirect('home')


class GetVisualizationData(APIView):
    """Get the visualization data."""

    decorators = [login_required]

    def post(self, request):
        records = list(request.DATA)
        myjsonAU = myPubMedQueryForD3js.computeTeamLeaderGraph(records)
        return Response(myjsonAU)
