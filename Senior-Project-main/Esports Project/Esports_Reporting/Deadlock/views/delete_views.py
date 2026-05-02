from pyexpat.errors import messages
from django.shortcuts import get_object_or_404, render, redirect
from Deadlock import models, forms

def delete_dl_hero_display(request):
	"""Renders a display of all the agents with buttons to remove them.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to delete an hero from the database
	"""

	DeadlockHeroes = models.Deadlock_Hero.objects.all()
	return render(request, 'delete_templates/delete_dl_hero_display.html', {"DeadlockHeroes": DeadlockHeroes})

def delete_dl_hero(request, pk):
	"""Deletes a hero from the database.

	Args:
		request
		pk - primary key/id of the hero to be deleted

	Returns:
		render: returns a rendred html page with a form to delete an agent from the database
	"""
	
	hero = models.Deadlock_Hero.objects.get(id=pk)
	hero.delete()
	
	DeadlockHeroes = models.Deadlock_Hero.objects.all()
	return render(request, 'delete_templates/delete_dl_hero_display.html', {"DeadlockHeroes": DeadlockHeroes})

def delete_dl_team(request, pk):
	"""Deletes a team from the database.

	Args:
		response
		pk (int): primary key of the team to delete

	Returns:
		redirect: sends the user to the team roster page of the team that was deleted
	"""
	DLTeam = models.Deadlock_Team.objects.get(id=pk)
	DLTeam.delete()
	return redirect('dl-rosters')

def delete_dl_player(request, pk):
	"""Deletes a team from the database.

	Args:
		response
		pk (int): primary key of the team to delete

	Returns:
		redirect: sends the user to the team roster page of the team that was deleted
	"""
	valPlayer = models.Valorant_Player.objects.get(id=pk)
	valPlayer.delete()
	return redirect('../val-team-roster/<int:pk>')

def delete_dl_match(request, match_id):
    """
    Delete a Deadlock match safely and redirect back to the team history page.
    """
    match = get_object_or_404(models.Deadlock_Match, pk=match_id)

    if request.method == 'POST':
        team_id = match.team_id.id  # save team ID before deletion
        match.delete()
        # Redirect back to the same team's match history page
        return redirect('dl-team-match-history', team_id=team_id)

    # If GET request, just redirect back (don't allow deletion)
    return redirect('dl-team-match-history', team_id=match.team_id.id)
