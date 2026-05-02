from django.urls import path,include
from .views import team_views, add_views, delete_views, player_views, match_views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.views import LogoutView

urlpatterns = [
    # Team Paths
	path('rosters/', team_views.valorant_rosters, name='val-rosters'),
    path('team/<int:pk>/', team_views.valorant_team_roster, name='val-team-roster'),
    path('toggleActive/<int:pk>/', team_views.toggle_val_player_active, name='toggle-val-player-active'),
    path('matchHistory/<int:team_id>/', team_views.render_val_team_match_history, name='val-team-match-history'),
    
    # Add Paths
    path('createTeam/', add_views.create_val_team, name='create-val-team'),
    path('addAgent/', add_views.add_agent, name='add-val-agent'),
    path('addMap/', add_views.add_map, name='add-val-map'),
    path('addValPlayer/<int:pk>', add_views.add_val_player_to_roster, name='add-val-player'),
    path('addValMatch/<int:pk>', add_views.add_val_match, name='add-val-match'),
    path('addValgame/<int:pk>/', add_views.add_val_game, name='add-val-game'),

    # Delete Paths
    path('deleteAgent/', delete_views.delete_agent_display, name='delete-val-agent-display'),
    path('deleteAgent/<int:pk>/', delete_views.delete_agent, name='delete-val-agent'),
    path('deleteMap/', delete_views.delete_val_map_display, name='delete-val-map-display'),
    path('deleteMap/<int:pk>/', delete_views.delete_val_map, name='delete-val-map'),
    path('deleteteam/<int:pk>', delete_views.delete_val_team, name='delete-val-team'),
    path('deletePlayer/<int:pk>', delete_views.delete_val_player, name='delete-val-player'),
    path('deleteMatch/<int:match_id>/', delete_views.delete_val_match, name='delete-val-match'),

    # Player Paths
    path('playerStats/<int:pk>', player_views.val_player_stats, name='val-player-stats'),

    # Match Paths
    path('match/<int:match_id>/games/', match_views.valorant_match_games, name='valorant_match_games'),
    path('game/<int:pk>/stats/', match_views.valorant_game_stats, name='valorant-game-stats'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)