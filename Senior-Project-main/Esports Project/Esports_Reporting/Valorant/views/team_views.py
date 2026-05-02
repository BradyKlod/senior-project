from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Q
from Valorant import models
	
def valorant_rosters(request):
	"""This function is used to display all Valorant teams that have been created.

	Args:
		request

	Returns:
		render: returns a rendred html page with all Overwatch teams that have been created
	"""
	ValorantTeams = models.Valorant_Team.objects.all()
	return render(request, 'team_templates/Valorant_rosters.html', {"ValorantTeams": ValorantTeams})



def valorant_team_roster(request, pk):
	team, ValMatches = team_match_history(pk)
	# get only players who is_active is True
	activePlayers = models.Valorant_Player.objects.filter(team_id=team.id, is_active = True)
	inactivePlayers = models.Valorant_Player.objects.filter(team_id=team.id, is_active = False)
	# get one picture from each map type
	map_stats = map_winrates(team.id)

	view = {
		"Val_Team": team,
		"activeRoster": activePlayers,
		"inactiveRoster": inactivePlayers,
		"Matches": ValMatches,
		"Map_Stats": map_stats,
	}

	return render(request, 'team_templates/Valorant_team_roster.html', view)



def team_match_history(team_id):
	""""
	This function gets the match history of a team.

	Args:
		team_id: id of the team whos match history is being gotten

	Returns:
		team: the name of the team
		matches: match history of given team
	"""

    # Get the team, get_object_or_404 is a django method
	team = get_object_or_404(models.Valorant_Team, pk=team_id)
	
    # Get all matches for this team, newest first
	matches = (
        models.Valorant_Match.objects
        .filter(team_id=team)
        .order_by('-match_date')
        .select_related('team_id')  # fetch team to avoid extra queries
        .prefetch_related(
            'valorant_game_set',  # fetch all games in this match
            'valorant_game_set__valorant_game_player_set__player'  # fetch players for each game
        )
    )

    # Send both the team name and their matches to the template using a dictionary
	return team, matches

def render_val_team_match_history(request, team_id):
    """
    Display match history for a Valorant team, including opponents,
    results, team scores, games, and player stats.
    """
    team = get_object_or_404(models.Valorant_Team, pk=team_id)

    # Get all matches for this team, newest first
    matches = (
        models.Valorant_Match.objects
        .filter(team_id=team)
        .order_by('-match_date')
        .prefetch_related(
            'valorant_game_set',  # all games in match
            'valorant_game_set__valorant_game_player_set',  # players in each game
            'valorant_game_set__valorant_game_player_set__player_id',  # player info
            'valorant_game_set__valorant_player_stats_set',  # stats per player per game
        )
    )

    # Build structured data for template
    match_history = []
    for match in matches:
        games_data = []
        for game in match.valorant_game_set.all():
            players_data = []
            for gp in game.valorant_game_player_set.all():
                # Try to get stats if available
                stats = getattr(game, 'valorant_player_stats_set', None)
                player_stats = None
                if stats:
                    player_stats = stats.filter(player_id=gp.player_id).first()
                players_data.append({
                    'player': gp.player_id,
                    'team_side': gp.team_side,
                    'stats': player_stats,
                })
            games_data.append({
                'game': game,
                'players': players_data
            })

        match_history.append({
            'match': match,
            'opponent': match.opponent,
            'team_score': match.team_score,
            'opponent_score': match.opponent_score,
            'result': 'win' if match.team_win else 'loss' if match.team_score != match.opponent_score else 'draw',
            'games': games_data,
        })

    context = {
        'team': team,
        'matches': match_history
    }

    return render(request, 'team_templates/Valorant_Team_History.html', context)

def map_winrates(team_id):
	"""
	This function is used to get the winrates for each map type for a team.

	Args:
		team_id: id of the team to get winrates for

	Returns:
		map_winrates: a list of winrates by map

	"""
    # Get the team or raise 404 automatically
	team = get_object_or_404(models.Valorant_Team, pk=team_id)

    # Get all games for this team
	games = models.Valorant_Game.objects.filter(match_id__team_id=team)

    # Aggregate win/loss per map
	map_stats = (
        games
        .values('map_name')  # group by map
        .annotate(
            total_games=Count('id'),
            wins=Count('id', filter=Q(team_win=True))
        )
        .order_by('-wins')  # optional: most wins first
    )

    # Calculate win rate for each map
	map_winrates = []
	for m in map_stats:
		winrate = (m['wins'] / m['total_games'] * 100) if m['total_games'] > 0 else 0
		map_winrates.append({
            'map_name': m['map_name'],
            'total_games': m['total_games'],
            'wins': m['wins'],
            'winrate': round(winrate, 2)
        })

	return map_winrates

def toggle_val_player_active(request, pk):
	"""Deletes a team from the database.

	Args:
		response
		pk (int): primary key of the team to delete

	Returns:
		redirect: sends the user to the team roster page of the team that was deleted
	"""
	valPlayer = models.Valorant_Player.objects.get(id=pk)
	valPlayer.is_active = not valPlayer.is_active
	valPlayer.save()

	return redirect('val-team-roster', pk = valPlayer.team_id.pk)