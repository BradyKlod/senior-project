from django.shortcuts import render, redirect, get_object_or_404
from django.forms import modelformset_factory
from Deadlock import models, forms

def create_dl_team(request):
	"""Creates a new Valorant team.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to create a new Valorant team
	"""
	if request.method == "POST":
		form = forms.Deadlock_Team_Form(request.POST)
		if form.is_valid():
			form.save()
			return redirect('../rosters')
	else:
		form = forms.Deadlock_Team_Form()
	return render(request, 'add_templates/create_dl_team.html', {'form': form})

def add_dl_player_to_roster(request, pk):
	"""This function is ued to add a new player to a team's roster.

	Args:
		request
		pk (int): primary key of the team to add the player to

	Returns:
		render: returns a rendred html page with a form to add a player to a roster 
	"""
	team = models.Deadlock_Team.objects.get(id=pk)
	if request.method == "POST":
		form = forms.Deadlock_Player_Form(request.POST)
		if form.is_valid():
			form.save()
			return redirect('dl-team-roster', pk=pk)
	else:
		form = forms.Valorant_Player_Form()
	return render(request, 'add_templates/add_dl_player.html', {'form': form, 'team': team})

def add_dl_hero(request):
	"""This function is used to add a new agent to the database.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to add a hero to the database
	"""
	if request.method == "POST":
		form = forms.Deadlock_Hero_Form(request.POST, request.FILES)
		print(form)
		if form.is_valid():
			form.save()
			return redirect('dl-rosters')
	else:
		form = forms.Deadlock_Hero_Form()
	return render(request, 'add_templates/add_dl_hero.html', {'form': form})	

def add_dl_match(request, pk):
    """
    This function is used to add a new Valorant match to the database.
    After the match is created, it redirects to add the games for that match.
    """

    team = get_object_or_404(models.Deadlock_Team, id=pk)

    if request.method == "POST":
        form = forms.Deadlock_Match_Form(request.POST, request.FILES)
        if form.is_valid():
            # Save the match instance but get the saved object
            match = form.save(commit=False)
            match.team = team  # link match to the team
            match.save()

            # After saving the match, redirect to add_val_game view for this match
            return redirect('add-dl-game', pk=match.id)

    else:
        form = forms.Deadlock_Match_Form()

    return render(request, 'add_templates/add_dl_match.html', {
        'form': form,
        'team': team
    })

def add_dl_game(request, pk):
    # Get match
    match = get_object_or_404(models.Deadlock_Match, id=pk)

    # Total maps required for this match
    total_maps_required = match.team_score + match.opponent_score

    # Maps already entered
    existing_maps = models.Deadlock_Game.objects.filter(match_id=match).count()

    # Prevent extra submissions
    if existing_maps >= total_maps_required:
        return redirect("dl-team-roster", pk=match.team_id.id)

    # Player stats formset
    PlayerStatsFormSet = modelformset_factory(
        models.Deadlock_Player_Stats,
        form=forms.Deadlock_Player_Stats_Form,
        extra=6
    )

    if request.method == "POST":
        game_form = forms.Deadlock_Game_Form(request.POST)
        player_formset = PlayerStatsFormSet(
            request.POST,
            queryset=models.Deadlock_Player_Stats.objects.none(),
            form_kwargs={'team': match.team_id}
        )

        if game_form.is_valid() and player_formset.is_valid():
            # Save game (map)
            game = game_form.save(commit=False)
            game.match_id = match
            game.save()

            # Save player stats
            stats_instances = player_formset.save(commit=False)
            for stat in stats_instances:
                stat.game_id = game
                stat.save()

            player_formset.save_m2m()

            existing_maps += 1

            # Loop until all maps are added
            if existing_maps < total_maps_required:
                return redirect("add-dl-game", pk=match.id)

            # Done → go to team page
            return redirect("dl-team-roster", pk=match.team_id.id)

        else:
            print("Game form errors:", game_form.errors)
            print("Player formset errors:", player_formset.errors)

    else:
        game_form = forms.Deadlock_Game_Form()
        player_formset = PlayerStatsFormSet(
            queryset=models.Deadlock_Player_Stats.objects.none(),
            form_kwargs={'team': match.team_id}
        )

    return render(request, "add_templates/add_dl_game.html", {
        "game_form": game_form,
        "player_formset": player_formset,
        "match": match,
        "current_map": existing_maps + 1,
        "total_maps": total_maps_required,
    })