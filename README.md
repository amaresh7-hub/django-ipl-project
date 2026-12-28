# IPL Analytics Dashboard

A web-based IPL Data Analytics Dashboard built using **Python, Django, SQLite, JavaScript, and Highcharts**.

The project analyzes IPL match and ball-by-ball datasets to generate meaningful statistics and interactive visualizations.

## Features

The dashboard provides four major visualizations:

### 1. Matches Per Year
- Displays the total number of IPL matches played in each season.
- Uses a column chart.

### 2. Team Wins Across Seasons
- Displays the number of matches won by each team across all IPL seasons.
- Uses a stacked column chart.
- Each team is represented by a different colour.

### 3. Extra Runs Conceded
- Displays the total extra runs conceded by each bowling team during IPL 2016.
- Uses a pie chart.

### 4. Top 10 Economical Bowlers
- Displays the top 10 economical bowlers during IPL 2015.
- Uses a column chart.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML | Page structure |
| CSS | Styling and responsive design |
| JavaScript | API data handling |
| Highcharts | Data visualization |

## Project Structure

```text
django-ipl-project/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── ipl/
│   ├── migrations/
│   │
│   ├── management/
│   │   └── commands/
│   │       └── import_ipl.py
│   │
│   ├── templates/
│   │   └── ipl/
│   │       ├── base.html
│   │       ├── matches_per_year.html
│   │       ├── team_wins.html
│   │       ├── extra_runs.html
│   │       └── economical_bowlers.html
│   │
│   ├── static/
│   │   └── ipl/
│   │       ├── css/
│   │       │   └── dashboard.css
│   │       │
│   │       └── js/
│   │           ├── matches_per_year.js
│   │           ├── team_wins.js
│   │           ├── extra_runs.js
│   │           └── economical_bowlers.js
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── page_urls.py
│
├── data/
│   ├── matches.csv
│   └── deliveries.csv
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd django-ipl-project
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the IPL datasets

Place the following CSV files inside the `data/` directory:

- `matches.csv`
- `deliveries.csv`

### 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Import IPL datasets

Run the custom Django management command:

```bash
python manage.py import_ipl
```

This imports the match and delivery records into the database using bulk database operations and atomic transactions.

### 7. Run the development server

```bash
python manage.py runserver
```

Open the dashboard:

```text
http://127.0.0.1:8000/
```

## Dashboard Pages

| Dashboard | URL |
|---|---|
| Matches Per Year | `/dashboard/matches-per-year/` |
| Team Wins | `/dashboard/team-wins/` |
| Extra Runs | `/dashboard/extra-runs/` |
| Economical Bowlers | `/dashboard/economical-bowlers/` |

## API Endpoints

The project provides four JSON API endpoints.

| Endpoint | Description |
|---|---|
| `/api/matches_per_year/` | Number of matches per IPL season |
| `/api/matches_won_by_team/` | Matches won by each team per season |
| `/api/extra_runs_conceded/` | Extra runs conceded by each team in 2016 |
| `/api/top_economical_bowlers/` | Top 10 economical bowlers in 2015 |

## Database Models

The project uses two main Django models:

**Match**
- Stores IPL match information.
- Includes season, teams, venue, winner, and match results.

**Delivery**
- Stores ball-by-ball delivery information.
- Includes batsman, bowler, runs, extras, and dismissal details.
- Uses a ForeignKey relationship with the Match model.

Relationship:

```text
Match (One) -------- (Many) Delivery
```

## Django Concepts Used

- Django Models and ORM
- Database migrations
- ForeignKey relationships
- QuerySet filtering
- Aggregation using `Count()` and `Sum()`
- Grouping using `values()` and `annotate()`
- Custom management commands
- Bulk database operations
- Database transactions
- JSON responses
- Django URL routing
- Template inheritance
- Static files

