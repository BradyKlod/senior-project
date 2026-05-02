from django import forms
from .models import *

# =========================
# Deadlock Team Form
# =========================
class Deadlock_Team_Form(forms.ModelForm):
    class Meta:
        model = Deadlock_Team
        fields = ['name', 'year_fall', 'year_spring', 'varsity']

# =========================
# Deadlock Player Form
# =========================
class Deadlock_Player_Form(forms.ModelForm):
    class Meta:
        model = Deadlock_Player
        fields = ['team_id', 'username', 'first_name', 'last_name', 'is_active']

# =========================
# Deadlock Match Form
# =========================
class Deadlock_Match_Form(forms.ModelForm):
    class Meta:
        model = Deadlock_Match
        fields = ['team_id', 'opponent', 'team_score', 'opponent_score', 'team_win', 'match_date']

# =========================
# Deadlock Game Form
# =========================
class Deadlock_Game_Form(forms.ModelForm):
    class Meta:
        model = Deadlock_Game
        exclude = ['match_id']  # match_id will be assigned in the view based on the match we're adding games to

# =========================
# Deadlock GamePlayer Form
# =========================
class Deadlock_Game_Player_Form(forms.ModelForm):
    class Meta:
        model = Deadlock_Game_Player
        fields = ['game_id', 'player_id', 'team_side']

# =========================
# Deadlock PlayerStats Form
# =========================
class Deadlock_Player_Stats_Form(forms.ModelForm):
    hero = forms.ModelChoiceField(
        queryset=Deadlock_Hero.objects.none(),  # initially empty
        required=False,
        empty_label="Select Hero"
    )

    class Meta:
        model = Deadlock_Player_Stats
        exclude = ['game_id']  # assigned in the view

    def __init__(self, *args, **kwargs):
        team = kwargs.pop('team', None)
        super().__init__(*args, **kwargs)

        # Populate hero dropdown
        self.fields['hero'].queryset = Deadlock_Hero.objects.all().order_by('hero_name')
        self.fields['hero'].label_from_instance = lambda obj: obj.hero_name

        # Limit player dropdown to active players on this team
        if team:
            self.fields['player_id'].queryset = Deadlock_Player.objects.filter(
                team_id=team,
                is_active=True
            )

class Deadlock_Hero_Form(forms.ModelForm):
    class Meta:
        model = Deadlock_Hero
        fields = ['hero_name', 'hero_image']