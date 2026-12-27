
import csv
from datetime import date

from django.conf import settings
from django.core.management.base import BaseCommand
from django.db import transaction

from ipl.models import Match, Delivery


class Command(BaseCommand):

    help = "Import IPL matches and deliveries from CSV files"

    def handle(self, *args, **kwargs):

        matches_file = settings.BASE_DIR / "data" / "matches.csv"
        deliveries_file = settings.BASE_DIR / "data" / "deliveries.csv"

        with transaction.atomic():

            # Remove old records before importing again.
            Match.objects.all().delete()

            # ---------------- IMPORT MATCHES ----------------

            self.stdout.write("Importing matches...")

            matches = []

            with open(matches_file, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    match = Match(
                        id=int(row["id"]),
                        season=int(row["season"]),
                        city=row["city"] or None,
                        date=date.fromisoformat(row["date"]),
                        team1=row["team1"],
                        team2=row["team2"],
                        toss_winner=row["toss_winner"],
                        toss_decision=row["toss_decision"],
                        result=row["result"],
                        dl_applied=bool(int(row["dl_applied"])),
                        winner=row["winner"] or None,
                        win_by_runs=int(row["win_by_runs"] or 0),
                        win_by_wickets=int(row["win_by_wickets"] or 0),
                        player_of_match=row["player_of_match"] or None,
                        venue=row["venue"],
                        umpire1=row["umpire1"] or None,
                        umpire2=row["umpire2"] or None,
                        umpire3=row["umpire3"] or None,
                    )

                    matches.append(match)

            Match.objects.bulk_create(matches, batch_size=1000)

            self.stdout.write(
                self.style.SUCCESS(f"Imported {len(matches)} matches.")
            )

            # ---------------- IMPORT DELIVERIES ----------------

            self.stdout.write("Importing deliveries...")

            deliveries = []
            total_deliveries = 0

            with open(
                deliveries_file, newline="", encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)

                for row in reader:
                    delivery = Delivery(
                        match_id=int(row["match_id"]),
                        inning=int(row["inning"]),
                        batting_team=row["batting_team"],
                        bowling_team=row["bowling_team"],
                        over=int(row["over"]),
                        ball=int(row["ball"]),
                        batsman=row["batsman"],
                        non_striker=row["non_striker"],
                        bowler=row["bowler"],
                        is_super_over=bool(int(row["is_super_over"])),
                        wide_runs=int(row["wide_runs"] or 0),
                        bye_runs=int(row["bye_runs"] or 0),
                        legbye_runs=int(row["legbye_runs"] or 0),
                        noball_runs=int(row["noball_runs"] or 0),
                        penalty_runs=int(row["penalty_runs"] or 0),
                        batsman_runs=int(row["batsman_runs"] or 0),
                        extra_runs=int(row["extra_runs"] or 0),
                        total_runs=int(row["total_runs"] or 0),
                        player_dismissed=row["player_dismissed"] or None,
                        dismissal_kind=row["dismissal_kind"] or None,
                        fielder=row["fielder"] or None,
                    )

                    deliveries.append(delivery)

                    # Insert records in batches of 5000.
                    if len(deliveries) == 5000:
                        Delivery.objects.bulk_create(
                            deliveries,
                            batch_size=5000
                        )

                        total_deliveries += len(deliveries)
                        deliveries.clear()

            # Insert the remaining records.
            if deliveries:
                Delivery.objects.bulk_create(
                    deliveries,
                    batch_size=5000
                )
                total_deliveries += len(deliveries)

            self.stdout.write(
                self.style.SUCCESS(
                    f"Imported {total_deliveries} deliveries."
                )
            )

        self.stdout.write(
            self.style.SUCCESS("IPL dataset imported successfully!")
        )
