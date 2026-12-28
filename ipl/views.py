from django.shortcuts import render

from django.http import JsonResponse
from django.db.models import Count, Sum, F, Q, ExpressionWrapper, FloatField

from .models import Match, Delivery
# Create your views here.


def matches_per_year(request):

    matches = (
        Match.objects
        .values("season")
        .annotate(total_matches=Count("id"))
        .order_by("season")
    )

    data = list(matches)

    return JsonResponse(data, safe=False)



def matches_won_by_team(request):

    matches = (
        Match.objects
        .exclude(winner__isnull=True)
        .exclude(winner="")
        .values("season", "winner")
        .annotate(total_wins=Count("id"))
        .order_by("season", "winner")
    )

    data = {}

    for match in matches:
        season = str(match["season"])
        team = match["winner"]
        wins = match["total_wins"]

        if season not in data:
            data[season] = {}

        data[season][team] = wins

    return JsonResponse(data)



def extra_runs_conceded(request):

    teams = (
        Delivery.objects
        .filter(match__season=2016)
        .values("bowling_team")
        .annotate(total_extra_runs=Sum("extra_runs"))
        .order_by("-total_extra_runs")
    )

    data = {}

    for team in teams:
        data[team["bowling_team"]] = team["total_extra_runs"]

    return JsonResponse(data)



def top_economical_bowlers(request):

    bowlers = (
        Delivery.objects
        .filter(match__season=2015)
        .values("bowler")
        .annotate(
            runs_conceded=Sum(
                F("total_runs") - F("bye_runs") - F("legbye_runs") - F("penalty_runs")
            ),
            legal_balls=Count(
                "id",
                filter=Q(wide_runs=0, noball_runs=0)
            )
        )
        .filter(legal_balls__gt=0)
        .annotate(
            economy=ExpressionWrapper(
                F("runs_conceded") * 6.0 / F("legal_balls"),
                output_field=FloatField()
            )
        )
        .order_by("economy")[:10]
    )

    data = list(bowlers)

    return JsonResponse(data, safe=False)


def dashboard(request):
    return render(request, "ipl/dashboard.html")




def matches_per_year_page(request):
    return render(
        request,
        "ipl/matches_per_year.html"
    )


def team_wins_page(request):
    return render(
        request,
        "ipl/team_wins.html"
    )


def extra_runs_page(request):
    return render(
        request,
        "ipl/extra_runs.html"
    )


def economical_bowlers_page(request):
    return render(
        request,
        "ipl/economical_bowlers.html"
    )