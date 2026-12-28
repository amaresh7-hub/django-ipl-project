# IPL Data Analytics Dashboard

A Django-based IPL Data Analytics Dashboard that analyzes match and ball-by-ball delivery data from 2008 to 2017. The project uses Django ORM for database queries and Highcharts for interactive data visualization.

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Data Visualization:** Highcharts
- **Data Source:** IPL Matches and Deliveries CSV datasets

## Project Structure

```text
django-ipl-project/
├── config/
├── ipl/
│   ├── management/commands/
│   │   └── import_ipl.py
│   ├── migrations/
│   ├── static/ipl/
│   │   ├── css/
│   │   └── js/
│   ├── templates/ipl/
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── data/
│   ├── matches.csv
│   └── deliveries.csv
├── manage.py
├── requirements.txt
└── README.md
```

## Features

1. Number of IPL matches played per season.
2. Number of matches won by each team per season.
3. Extra runs conceded by each bowling team in 2016.
4. Top 10 economical bowlers in 2015.
5. Interactive Highcharts dashboard.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd django-ipl-project
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the dataset

Place the following files inside the `data/` directory:

- matches.csv
- deliveries.csv

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Import IPL data

```bash
python manage.py import_ipl
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/api/

## API Endpoints

| Endpoint | Description |
|---|---|
| `/api/matches_per_year/` | Matches per IPL season |
| `/api/matches_won_by_team/` | Team-wise wins per season |
| `/api/extra_runs_conceded/` | Extra runs conceded in 2016 |
| `/api/top_economical_bowlers/` | Top 10 economical bowlers in 2015 |

## Database Models

- **Match:** Stores match-level information.
- **Delivery:** Stores ball-by-ball information and references Match through a ForeignKey.

## Key Django Concepts Used

- Django Models and ORM
- ForeignKey relationships
- Database migrations
- Custom management commands
- Bulk database insertion
- Database transactions using `transaction.atomic()`
- Aggregation using `Count()` and `Sum()`
- Query expressions using `F()`
- JSON APIs

## Dashboard

The dashboard uses Highcharts to display the IPL analytics through interactive visualizations.
