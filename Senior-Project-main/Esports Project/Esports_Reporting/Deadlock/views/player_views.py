from django.shortcuts import render, get_object_or_404
from django.db.models import Avg, Count, Sum, Case, When, IntegerField
from Deadlock.models import Deadlock_Player, Deadlock_Game, Deadlock_Player_Stats

def dl_player_stats(request, pk):
    # Get the player
    player = get_object_or_404(Deadlock_Player, id=pk)

    # All stats for this player
    stats_qs = Deadlock_Player_Stats.objects.filter(player_id=player)

    # =========================
    # Overall Stats
    # =========================
    overall = stats_qs.aggregate(
        games_played=Count('id'),
        total_kills=Sum('kills'),
        total_deaths=Sum('deaths'),
        total_assists=Sum('assists'),
        total_souls=Sum('souls'),
        total_player_damage=Sum('player_damage'),
        total_obj_damage=Sum('obj_damage'),
        total_healing=Sum('healing'),
    )

    # =========================
    # Win rate (per game)
    # =========================
    games_qs = Deadlock_Game.objects.filter(
        deadlock_player_stats__player_id=player
    ).distinct()

    total_games = games_qs.count()
    wins = games_qs.filter(team_win=True).count()
    winrate = round((wins / total_games) * 100, 1) if total_games > 0 else 0

    # K/D ratio
    kd_ratio = (
        round(overall['total_kills'] / overall['total_deaths'], 2)
        if overall['total_deaths'] else 0
    )

    # =========================
    # Hero Stats
    # =========================
    hero_stats = (
        stats_qs
        .exclude(hero__isnull=True)
        .values('hero')
        .annotate(
            games_played=Count('id'),
            wins=Count(
                Case(
                    When(game_id__team_win=True, then=1),
                    output_field=IntegerField()
                )
            ),
            total_kills=Sum('kills'),
            total_deaths=Sum('deaths'),
            total_assists=Sum('assists'),
            total_souls=Sum('souls'),
            total_player_damage=Sum('player_damage'),
            total_obj_damage=Sum('obj_damage'),
            total_healing=Sum('healing'),
        )
        .order_by('-games_played')
    )

    # Add calculated fields for each hero
    for hero in hero_stats:
        hero['winrate'] = (
            round((hero['wins'] / hero['games_played']) * 100, 1)
            if hero['games_played'] > 0 else 0
        )
        hero['kd_ratio'] = (
            round(hero['total_kills'] / hero['total_deaths'], 2)
            if hero['total_deaths'] else 0
        )

    context = {
        'player': player,
        'overall': overall,
        'winrate': winrate,
        'kd_ratio': kd_ratio,
        'hero_stats': hero_stats,
    }

    return render(request, 'player_templates/dl_player_stats.html', context)
