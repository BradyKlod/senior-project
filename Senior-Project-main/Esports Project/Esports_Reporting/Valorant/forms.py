from django import forms
from .models import *

# =========================
# Valorant Team Form
# =========================
class Valorant_Team_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Team
        fields = ['name', 'year_fall', 'year_spring', 'varsity']

# =========================
# Valorant Player Form
# =========================
class Valorant_Player_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Player
        fields = ['team_id', 'username', 'first_name', 'last_name', 'role', 'is_active']

# =========================
# Valorant Match Form
# =========================
class Valorant_Match_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Match
        fields = ['team_id', 'opponent', 'team_score', 'opponent_score', 'team_win', 'match_date']

# =========================
# Valorant Game Form
# =========================
class Valorant_Game_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Game
        exclude = ['match_id']  # assign match in the view

# =========================
# Valorant GamePlayer Form
# =========================
class Valorant_Game_Player_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Game_Player
        fields = ['game_id', 'player_id', 'team_side']

# =========================
# Valorant PlayerStats Form
# =========================
class Valorant_Player_Stats_Form(forms.ModelForm):
    agent = forms.ModelChoiceField(
        queryset=Valorant_Agent.objects.none(),
        required=False,
        empty_label="Select Agent"
    )

    class Meta:
        model = Valorant_Player_Stats
        exclude = ['game_id']  # assign in view

    def __init__(self, *args, **kwargs):
        team = kwargs.pop('team', None)
        super().__init__(*args, **kwargs)

        # Populate agent dropdown
        self.fields['agent'].queryset = Valorant_Agent.objects.all().order_by('agent_name')
        self.fields['agent'].label_from_instance = lambda obj: obj.agent_name

        # Limit player dropdown by team
        if team:
            self.fields['player_id'].queryset = Valorant_Player.objects.filter(
                team_id=team,
                is_active=True
            )



class Valorant_Agent_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Agent
        fields = ['agent_name', 'agent_role', 'agent_image']

class Valorant_Map_Form(forms.ModelForm):
    class Meta:
        model = Valorant_Map
        fields = ['map_name', 'map_image']