from django.urls import path
from . import views
from django.shortcuts import redirect

urlpatterns = [
    path(
        "matches_per_year/",
        views.matches_per_year,
        name="matches_per_year"
    ),

    path(
        "matches_won_by_team/",
        views.matches_won_by_team,
        name="matches_won_by_team"
    ),

    path(
        "extra_runs_conceded/",
        views.extra_runs_conceded,
        name="extra_runs_conceded"
    ),

    path(
        "top_economical_bowlers/",
        views.top_economical_bowlers,
        name="top_economical_bowlers"
    ),
    path("", lambda request: redirect("matches_per_year_page")),

]