from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import home
from .views import SportViewSet, TeamViewSet, PlayerViewSet, MatchViewSet, ResultViewSet

router = DefaultRouter()
router.register('api/sports', SportViewSet)
router.register('api/teams', TeamViewSet)
router.register('api/players', PlayerViewSet)
router.register('api/matches', MatchViewSet)
router.register('api/results', ResultViewSet)

urlpatterns = [
    path('', home, name='home'),   # 👈 БАШКЫ БЕТ
    path('', include(router.urls)),
]


