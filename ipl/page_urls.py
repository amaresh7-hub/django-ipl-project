from django.urls import path
from django.shortcuts import redirect

from . import views


def dashboard_home(request):
    return redirect("matches_per_year_page")


urlpatterns = [

    path("", dashboard_home, name="dashboard_home"),

    path(
        "matches-per-year/",
        views.matches_per_year_page,
        name="matches_per_year_page"
    ),

    path(
        "team-wins/",
        views.team_wins_page,
        name="team_wins_page"
    ),

    path(
        "extra-runs/",
        views.extra_runs_page,
        name="extra_runs_page"
    ),

    path(
        "economical-bowlers/",
        views.economical_bowlers_page,
        name="economical_bowlers_page"
    ),

]