from django.db import models

# =========================
# Valorant Team
# =========================
class Valorant_Team(models.Model):
    name = models.CharField(max_length=100)
    year_fall = models.IntegerField()
    year_spring = models.IntegerField()
    varsity = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# =========================
# Valorant Player
# =========================
class Valorant_Player(models.Model):
    team_id = models.ForeignKey(Valorant_Team, on_delete=models.CASCADE)
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)  # Duelist, Controller, etc
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.username


# =========================
# Valorant Match
# =========================
class Valorant_Match(models.Model):
    team_id = models.ForeignKey(Valorant_Team, on_delete=models.CASCADE)
    opponent = models.CharField(max_length=100)
    team_score = models.IntegerField()
    opponent_score = models.IntegerField()
    team_win = models.BooleanField()
    match_date = models.DateField()

# =========================
# Valorant Game (Map)
# =========================
class Valorant_Game(models.Model):
    match_id = models.ForeignKey(Valorant_Match, on_delete=models.CASCADE)
    map_name = models.CharField(max_length=100)
    team_score = models.IntegerField()
    opponent_score = models.IntegerField()
    team_win = models.BooleanField()
    notes = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.map_name} ({self.match})"

# =========================
# Game Participation (who played the map)
# =========================
class Valorant_Game_Player(models.Model):
    TEAM_SIDE_CHOICES = [
        ('team', 'Our Team'),
        ('opponent', 'Opponent'),
    ]

    game_id = models.ForeignKey(Valorant_Game, on_delete=models.CASCADE)
    player_id = models.ForeignKey(Valorant_Player, on_delete=models.CASCADE)
    team_side = models.CharField(max_length=20, choices=TEAM_SIDE_CHOICES)

    class Meta:
        unique_together = ('game_id', 'player_id')

    def __str__(self):
        return f"{self.player.username} in {self.game.map_name}"


# =========================
# Player Stats per Game
# =========================
class Valorant_Player_Stats(models.Model):
    player_id = models.ForeignKey(Valorant_Player, on_delete=models.CASCADE)
    game_id = models.ForeignKey(Valorant_Game, on_delete=models.CASCADE)
    
    agent = models.CharField(max_length=50, null=True, blank=True)
    avg_combat_score = models.IntegerField()
    kills = models.IntegerField()
    deaths = models.IntegerField()
    assists = models.IntegerField()
    econ_rating = models.IntegerField()
    first_bloods = models.IntegerField()
    plants = models.IntegerField()
    defuses = models.IntegerField()

    class Meta:
        unique_together = ('player_id', 'game_id')

    def __str__(self):
        return f"{self.player.username} stats on {self.game.map_name}"
    
class Valorant_Agent(models.Model):
    agent_name = models.CharField(max_length=100)
    agent_role = models.CharField(max_length=100)
    agent_image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.agent_name


class Valorant_Map(models.Model):
    map_name = models.CharField(max_length=100)
    map_image = models.ImageField(upload_to='images/')