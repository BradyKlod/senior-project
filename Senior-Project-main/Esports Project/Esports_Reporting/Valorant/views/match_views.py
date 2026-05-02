from django.shortcuts import render, get_object_or_404
from Valorant.models import Valorant_Match, Valorant_Game, Valorant_Player_Stats

def valorant_match_games(request, match_id):
    """
    Display all games (maps) played within a specific Valorant match.

    This view retrieves a single match and all associated games (maps)
    that were played as part of that match. It is intended to serve as
    a "match overview" page, similar to Valorant's post-match summary,
    where each map and its result are listed.

    Args:
        request (HttpRequest):
            The incoming HTTP request object.

        match_id (int):
            The primary key of the Valorant_Match to display.

    Returns:
        HttpResponse:
            Renders the 'Valorant_Match_Games.html' template with:
            
            Context:
                match (Valorant_Match):
                    The match object containing team, opponent,
                    score, and match date.

                games (QuerySet[Valorant_Game]):
                    A queryset of all games (maps) associated with
                    the match, ordered by ID (default chronological order).
    """

    # Retrieve the match or return 404 if not found
    match = get_object_or_404(Valorant_Match, id=match_id)

    # Retrieve all games associated with this match
    games = (
        Valorant_Game.objects
        .filter(match_id=match)
        .order_by('id')
    )

    context = {
        "match": match,
        "games": games,
    }

    return render(request, "match_templates/Valorant_Match_Games.html", context)

def valorant_game_stats(request, pk):
    game = get_object_or_404(
        Valorant_Game.objects.select_related('match_id', 'match_id__team_id'),
        pk=pk
    )

    stats = (
        Valorant_Player_Stats.objects
        .filter(game_id=game)
        .select_related('player_id')
        .order_by('-kills')
    )

    context = {
        'game': game,
        'stats': stats,
    }

    return render(request, 'match_templates/Valorant_Game_Stats.html', context)