from django.urls import path,include
from .views import team_views, add_views, delete_views, player_views, match_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Team Paths
	path('rosters/', team_views.deadlock_rosters, name='dl-rosters'),
    path('team/<int:pk>/', team_views.deadlock_team_roster, name='dl-team-roster'),
    path('toggleActive/<int:pk>/', team_views.toggle_dl_player_active, name='toggle-dl-player-active'),
    path('matchHistory/<int:team_id>/', team_views.render_dl_team_match_history, name='dl-team-match-history'),

    # Add Paths
    path('createTeam/', add_views.create_dl_team, name='create-dl-team'),
    path('addDLHero/', add_views.add_dl_hero, name='add-dl-hero'),
    path('addDLPlayer/<int:pk>', add_views.add_dl_player_to_roster, name='add-dl-player'),
    path('addDLMatch/<int:pk>', add_views.add_dl_match, name='add-dl-match'),
    path('addDLgame/<int:pk>/', add_views.add_dl_game, name='add-dl-game'),

    # Delete Paths
    path('deleteDLHero/', delete_views.delete_dl_hero_display, name='delete-dl-hero-display'),
    path('deleteDLHero/<int:pk>/', delete_views.delete_dl_hero , name='delete-dl-hero'),
    path('deleteteam/<int:pk>', delete_views.delete_dl_team, name='delete-dl-team'),
    path('deletePlayer/<int:pk>', delete_views.delete_dl_player, name='delete-dl-player'),
    path('match/<int:match_id>/delete/', delete_views.delete_dl_match, name='delete_dl_match'),

    # Player Paths
    path('playerStats/<int:pk>', player_views.dl_player_stats, name='dl-player-stats'),

    # Match Paths
    path('match/<int:match_id>/games/', match_views.deadlock_match_games, name='deadlock_match_games'),
    path('game/<int:pk>/stats/', match_views.deadlock_game_stats, name='deadlock-game-stats'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)