from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from Valorant import models, forms

def delete_agent_display(request):
	"""Renders a display of all the agents with buttons to remove them.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to delete an agent from the database
	"""

	ValorantAgents = models.Valorant_Agent.objects.all()
	return render(request, 'delete_templates/delete_agent_display.html', {"ValorantAgents": ValorantAgents})

def delete_agent(request, pk):
	"""Deletes a hero from the database.

	Args:
		request
		pk - primary key/id of the team to be deleted

	Returns:
		render: returns a rendred html page with a form to delete an agent from the database
	"""
	
	agent = models.Valorant_Agent.objects.get(id=pk)
	agent.delete()
	
	ValorantAgents = models.Valorant_Agent.objects.all()
	return render(request, 'delete_templates/delete_agent_display.html', {"ValorantAgents": ValorantAgents})

def delete_val_map_display(request):
	"""Renders a display of all the maps with buttons to remove them.

	Args:
		request

	Returns:
		render: returns a rendred html page with a form to delete a map from the database
	"""

	ValorantMaps = models.Valorant_Map.objects.all()
	return render(request, 'delete_templates/delete_val_map_display.html', {"ValorantMaps": ValorantMaps})

def delete_val_map(request, pk):
	"""Deletes a map from the database.

	Args:
		request
		pk - primary key/id of the team to be deleted

	Returns:
		render: returns a rendred html page with a form to delete a map from the database
	"""
	
	map = models.Valorant_Map.objects.get(id=pk)
	map.delete()
	
	ValorantMaps = models.Valorant_Map.objects.all()
	return render(request, 'delete_templates/delete_val_map_display.html', {"ValorantMaps": ValorantMaps})

def delete_val_team(request, pk):
	"""Deletes a team from the database.

	Args:
		response
		pk (int): primary key of the team to delete

	Returns:
		redirect: sends the user to the team roster page of the team that was deleted
	"""
	valTeam = models.Valorant_Team.objects.get(id=pk)
	valTeam.delete()
	return redirect('val-rosters')

def delete_val_player(request, pk):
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

def delete_val_match(request, match_id):
    if request.method == "POST":
        match = get_object_or_404(models.Valorant_Match, id=match_id)
        match.delete()
        messages.success(request, "Match deleted successfully!")
    return redirect(request.META.get('HTTP_REFERER', '/'))
