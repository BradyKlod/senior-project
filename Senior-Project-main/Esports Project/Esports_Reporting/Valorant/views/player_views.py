from django.shortcuts import render, get_object_or_404
from django.db.models import Avg, Count, Sum, Case, When, IntegerField
from Valorant.models import Valorant_Player, Valorant_Game, Valorant_Player_Stats

def val_player_stats(request, pk):
    player = get_object_or_404(Valorant_Player, id=pk)

    stats_qs = Valorant_Player_Stats.objects.filter(player_id=player)

    # =========================
    # Overall Stats
    # =========================
    overall = stats_qs.aggregate(
        games_played=Count('id'),
        total_kills=Sum('kills'),
        total_deaths=Sum('deaths'),
        total_assists=Sum('assists'),
        avg_acs=Avg('avg_combat_score'),
    )

    # Win rate (per map)
    games_qs = Valorant_Game.objects.filter(
        valorant_player_stats__player_id=player
    ).distinct()

    total_games = games_qs.count()
    wins = games_qs.filter(team_win=True).count()

    winrate = round((wins / total_games) * 100, 1) if total_games > 0 else 0

    kd_ratio = (
        round(overall['total_kills'] / overall['total_deaths'], 2)
        if overall['total_deaths'] else 0
    )

    # =========================
    # Agent Stats
    # =========================
    agent_stats = (
        stats_qs
        .exclude(agent__isnull=True)
        .values('agent')
        .annotate(
            games_played=Count('id'),
            wins=Count(
                Case(
                    When(game_id__team_win=True, then=1),
                    output_field=IntegerField(),
                )
            ),
            total_kills=Sum('kills'),
            total_deaths=Sum('deaths'),
            total_assists=Sum('assists'),
            avg_acs=Avg('avg_combat_score'),
        )
        .order_by('-games_played')
    )

    for agent in agent_stats:
        agent['winrate'] = (
            round((agent['wins'] / agent['games_played']) * 100, 1)
            if agent['games_played'] > 0 else 0
        )

        agent['kd_ratio'] = (
            round(agent['total_kills'] / agent['total_deaths'], 2)
            if agent['total_deaths'] else 0
        )

    context = {
        'player': player,
        'overall': overall,
        'winrate': winrate,
        'kd_ratio': kd_ratio,
        'agent_stats': agent_stats,
    }

    return render(request, 'player_templates/val_player_stats.html', context)
