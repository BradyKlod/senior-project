from django.forms import modelformset_factory
from django.shortcuts import render, redirect, get_object_or_404
from Valorant import models, forms

def create_val_team(request):
	"""Creates a new Valorant team.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to create a new Valorant team
	"""
	if request.method == "POST":
		form = forms.Valorant_Team_Form(request.POST)
		if form.is_valid():
			form.save()
			return redirect('../rosters')
	else:
		form = forms.Valorant_Team_Form()
	return render(request, 'add_templates/create_val_team.html', {'form': form})

def add_val_player_to_roster(request, pk):
	"""This function is ued to add a new player to a team's roster.

	Args:
		request
		pk (int): primary key of the team to add the player to

	Returns:
		render: returns a rendred html page with a form to add a player to a roster 
	"""
	team = models.Valorant_Team.objects.get(id=pk)
	if request.method == "POST":
		form = forms.Valorant_Player_Form(request.POST)
		if form.is_valid():
			form.save()
			return redirect('val-team-roster', pk=pk)
	else:
		form = forms.Valorant_Player_Form()
	return render(request, 'add_templates/add_val_player.html', {'form': form, 'team': team})

def add_agent(request):
	"""This function is used to add a new agent to the database.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to add a hero to the database
	"""
	if request.method == "POST":
		form = forms.Valorant_Agent_Form(request.POST, request.FILES)
		print(form)
		if form.is_valid():
			form.save()
			return redirect('val-rosters')
	else:
		form = forms.Valorant_Agent_Form()
	return render(request, 'add_templates/add_agent.html', {'form': form})	

def add_map(request):
	"""This function is used to add a new map to the database.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to add a map to the database
	"""
	if request.method == "POST":
		form = forms.Valorant_Map_Form(request.POST, request.FILES)
		print(form)
		if form.is_valid():
			form.save()
			return redirect('val-rosters')
	else:
		form = forms.Valorant_Map_Form()
	return render(request, 'add_templates/add_val_map.html', {'form': form})	

def add_val_match(request, pk):
    """
    This function is used to add a new Valorant match to the database.
    After the match is created, it redirects to add the games for that match.
    """

    team = get_object_or_404(models.Valorant_Team, id=pk)

    if request.method == "POST":
        form = forms.Valorant_Match_Form(request.POST, request.FILES)
        if form.is_valid():
            # Save the match instance but get the saved object
            match = form.save(commit=False)
            match.team = team  # link match to the team
            match.save()

            # After saving the match, redirect to add_val_game view for this match
            return redirect('add-val-game', pk=match.id)

    else:
        form = forms.Valorant_Match_Form()

    return render(request, 'add_templates/add_val_match.html', {
        'form': form,
        'team': team
    })


def add_val_game(request, pk):
    match = get_object_or_404(models.Valorant_Match, id=pk)

    # Total number of maps that should exist for this match
    total_maps_required = match.team_score + match.opponent_score

    # How many maps are already saved
    existing_maps = models.Valorant_Game.objects.filter(match_id=match).count()

    # Prevent adding more maps than allowed
    if existing_maps >= total_maps_required:
        return redirect("val-team-roster", pk=match.team_id.id)

    PlayerStatsFormSet = modelformset_factory(
        models.Valorant_Player_Stats,
        form=forms.Valorant_Player_Stats_Form,
        extra=5
    )

    if request.method == "POST":
        game_form = forms.Valorant_Game_Form(request.POST)
        player_formset = PlayerStatsFormSet(
            request.POST,
            queryset=models.Valorant_Player_Stats.objects.none(),
            form_kwargs={'team': match.team_id}
        )

        if game_form.is_valid() and player_formset.is_valid():
            # Save the game (map)
            game = game_form.save(commit=False)
            game.match_id = match
            game.save()

            # Save player stats
            stats_instances = player_formset.save(commit=False)
            for stat in stats_instances:
                stat.game_id = game
                stat.save()

            player_formset.save_m2m()

            # Re-count maps after saving
            existing_maps += 1

            # If more maps are needed, return to this same form
            if existing_maps < total_maps_required:
                return redirect("add-val-game", pk=match.id)

            # Otherwise, match is complete
            return redirect("val-team-roster", pk=match.team_id.id)

        else:
            print("Game form errors:", game_form.errors)
            print("Player formset errors:", player_formset.errors)

    else:
        game_form = forms.Valorant_Game_Form()
        player_formset = PlayerStatsFormSet(
            queryset=models.Valorant_Player_Stats.objects.none(),
            form_kwargs={'team': match.team_id}
        )

    return render(request, "add_templates/add_val_game.html", {
        "game_form": game_form,
        "player_formset": player_formset,
        "match": match,
        "current_map": existing_maps + 1,
        "total_maps": total_maps_required,
    })
