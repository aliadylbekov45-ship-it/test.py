from rest_framework import viewsets
from .models import *
from .serializers import *

class SportViewSet(viewsets.ModelViewSet):
    queryset = Sport.objects.all()
    serializer_class = SportSerializer

class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer

class PlayerViewSet(viewsets.ModelViewSet):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer

class MatchViewSet(viewsets.ModelViewSet):
    queryset = Match.objects.all()
    serializer_class = MatchSerializer

class ResultViewSet(viewsets.ModelViewSet):
    queryset = Result.objects.all()
    serializer_class = ResultSerializer
from django.shortcuts import render
from .models import Sport

def home(request):
    sports = Sport.objects.all()
    return render(request, 'home.html', {'sports': sports})
from django.shortcuts import render
from .models import Sport

def home(request):
    sports = Sport.objects.all()
    return render(request, 'home.html', {'sports': sports})
