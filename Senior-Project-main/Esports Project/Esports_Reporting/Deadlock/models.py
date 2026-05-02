from django.db import models

# =========================
# Deadlock Team
# =========================
class Deadlock_Team(models.Model):
    name = models.CharField(max_length=100)
    year_fall = models.IntegerField()
    year_spring = models.IntegerField()
    varsity = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# =========================
# Deadlock Player
# =========================
class Deadlock_Player(models.Model):
    team_id = models.ForeignKey(Deadlock_Team, on_delete=models.CASCADE)
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.username


# =========================
# Deadlock Match
# =========================
class Deadlock_Match(models.Model):
    team_id = models.ForeignKey(Deadlock_Team, on_delete=models.CASCADE)
    opponent = models.CharField(max_length=100)
    team_score = models.IntegerField()
    opponent_score = models.IntegerField()
    team_win = models.BooleanField()
    match_date = models.DateField()

# =========================
# Deadlock Game (Map)
# =========================
class Deadlock_Game(models.Model):
    match_id = models.ForeignKey(Deadlock_Match, on_delete=models.CASCADE)
    team_win = models.BooleanField()
    notes = models.TextField(null=True, blank=True)

# =========================
# Game Participation (who played the map)
# =========================
class Deadlock_Game_Player(models.Model):
    TEAM_SIDE_CHOICES = [
        ('team', 'Our Team'),
        ('opponent', 'Opponent'),
    ]

    game_id = models.ForeignKey(Deadlock_Game, on_delete=models.CASCADE)
    player_id = models.ForeignKey(Deadlock_Player, on_delete=models.CASCADE)
    team_side = models.CharField(max_length=20, choices=TEAM_SIDE_CHOICES)

    class Meta:
        unique_together = ('game_id', 'player_id')

    def __str__(self):
        return f"{self.player.username} in {self.game.map_name}"


# =========================
# Player Stats per Game
# =========================
class Deadlock_Player_Stats(models.Model):
    player_id = models.ForeignKey(Deadlock_Player, on_delete=models.CASCADE)
    game_id = models.ForeignKey(Deadlock_Game, on_delete=models.CASCADE)
    
    hero = models.CharField(max_length=50, null=True, blank=True)
    souls = models.IntegerField()
    kills = models.IntegerField()
    deaths = models.IntegerField()
    assists = models.IntegerField()
    player_damage = models.IntegerField()
    obj_damage = models.IntegerField()
    healing = models.IntegerField()

    class Meta:
        unique_together = ('player_id', 'game_id')

    def __str__(self):
        return f"{self.player.username} stats on {self.game.map_name}"
    
class Deadlock_Hero(models.Model):
    hero_name = models.CharField(max_length=100)
    hero_image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.hero_name