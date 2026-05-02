from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Q
from Deadlock import models
	
def deadlock_rosters(request):
	"""This function is used to display all Deadlock teams that have been created.

	Args:
		request

	Returns:
		render: returns a rendred html page with all Deadlock teams that have been created
	"""
	DeadlockTeams = models.Deadlock_Team.objects.all()
	return render(request, 'team_templates/deadlock_rosters.html', {"DeadlockTeams": DeadlockTeams})



def deadlock_team_roster(request, pk):
	DL_team, DLmatches = team_match_history(pk)
	# get only players who is_active is True
	activePlayers = models.Deadlock_Player.objects.filter(team_id=DL_team.id, is_active = True)
	inactivePlayers = models.Deadlock_Player.objects.filter(team_id=DL_team.id, is_active = False)
	# get one picture from each map type
	view = {
		"DL_Team": DL_team,
		"activeRoster": activePlayers,
		"inactiveRoster": inactivePlayers,
		"Matches": DLmatches,
	}

	return render(request, 'team_templates/Deadlock_team_roster.html', view)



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
	team = get_object_or_404(models.Deadlock_Team, pk=team_id)
	
    # Get all matches for this team, newest first
	matches = (
        models.Deadlock_Match.objects
        .filter(team_id=team)
        .order_by('-match_date')
        .select_related('team_id')  # fetch team to avoid extra queries
        .prefetch_related(
            'deadlock_game_set',  # fetch all games in this match
            'deadlock_game_set__deadlock_game_player_set__player'  # fetch players for each game
        )
    )

    # Send both the team name and their matches to the template using a dictionary
	return team, matches

def toggle_dl_player_active(request, pk):
	"""Deletes a team from the database.

	Args:
		response
		pk (int): primary key of the team to delete

	Returns:
		redirect: sends the user to the team roster page of the team that was deleted
	"""
	DLplayer = models.Deadlock_Player.objects.get(id=pk)
	DLplayer.is_active = not DLplayer.is_active
	DLplayer.save()

	return redirect('dl-team-roster', pk = DLplayer.team_id.pk)

def render_dl_team_match_history(request, team_id):
    """
    Display match history for a Deadlock team, including opponents,
    results, team scores, games, and player stats.
    """
    team = get_object_or_404(models.Deadlock_Team, pk=team_id)

    # Get all matches for this team, newest first
    matches = (
        models.Deadlock_Match.objects
        .filter(team_id=team)
        .order_by('-match_date')
        .prefetch_related(
            'deadlock_game_set',  # all games in match
            'deadlock_game_set__deadlock_game_player_set',  # players in each game
            'deadlock_game_set__deadlock_player_stats_set',  # stats per player per game
            'deadlock_game_set__deadlock_game_player_set__player_id',  # player info
        )
    )

    # Build structured data for template
    match_history = []

    for match in matches:
        games_data = []

        for game in match.deadlock_game_set.all():
            players_data = []

            for gp in game.deadlock_game_player_set.all():
                # Get stats for this player in this game
                player_stats = models.Deadlock_Player_Stats.objects.filter(
                    game_id=game,
                    player_id=gp.player_id
                ).first()

                players_data.append({
                    'player': gp.player_id,
                    'team_side': gp.team_side,
                    'stats': player_stats,
                })

            games_data.append({
                'game': game,
                'players': players_data,
            })

        # Determine match result
        if match.team_score > match.opponent_score:
            result = 'win'
        elif match.team_score < match.opponent_score:
            result = 'loss'
        else:
            result = 'draw'

        match_history.append({
            'match': match,
            'opponent': match.opponent,
            'team_score': match.team_score,
            'opponent_score': match.opponent_score,
            'result': result,
            'games': games_data,
        })

    context = {
        'team': team,
        'matches': match_history,
    }

    return render(request, 'team_templates/Deadlock_Team_History.html', context)