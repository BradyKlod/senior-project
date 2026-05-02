from django.shortcuts import render, get_object_or_404
from Deadlock.models import Deadlock_Match, Deadlock_Game, Deadlock_Game_Player, Deadlock_Player_Stats

def deadlock_match_games(request, match_id):
    """
    Display all games (maps) played within a specific Deadlock match.

    This view retrieves a single match and all associated games (maps)
    that were played as part of that match. It is intended to serve as
    a "match overview" page, similar to Deadlock's post-match summary,
    where each map and its result are listed.

    Args:
        request (HttpRequest):
            The incoming HTTP request object.

        match_id (int):
            The primary key of the Deadlock_Match to display.

    Returns:
        HttpResponse:
            Renders the 'Deadlock_Match_Games.html' template with:
            
            Context:
                match (Deadlock_Match):
                    The match object containing team, opponent,
                    score, and match date.

                games (QuerySet[Deadlock_Game]):
                    A queryset of all games (maps) associated with
                    the match, ordered by ID (default chronological order).
    """

    # Retrieve the match or return 404 if not found
    match = get_object_or_404(Deadlock_Match, id=match_id)

    # Retrieve all games associated with this match
    games = (
        Deadlock_Game.objects
        .filter(match_id=match)
        .order_by('id')
    )

    context = {
        "match": match,
        "games": games,
    }

    return render(request, "match_templates/Deadlock_Match_Games.html", context)

def deadlock_game_stats(request, pk):
    # Get the game
    game = get_object_or_404(
        Deadlock_Game.objects.select_related('match_id', 'match_id__team_id'),
        pk=pk
    )

    # Get all player stats for that game
    stats = (
        Deadlock_Player_Stats.objects
        .filter(game_id=game)
        .select_related('player_id')
        .order_by('-kills')
    )

    context = {
        'game': game,
        'stats': stats,
    }

    return render(request, 'match_templates/Deadlock_Game_Stats.html', context)