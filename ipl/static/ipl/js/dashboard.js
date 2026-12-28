
fetch("/api/matches_per_year/")

    .then(response => response.json())

    .then(data => {

        const years = data.map(item => item.season);

        const totalMatches = data.map(
            item => item.total_matches
        );

        Highcharts.chart("matches-chart", {

            chart: {
                type: "column"
            },

            title: {
                text: "IPL Matches Per Season"
            },

            xAxis: {
                categories: years
            },

            yAxis: {
                title: {
                    text: "Number of Matches"
                }
            },

            series: [
                {
                    name: "Matches",
                    data: totalMatches
                }
            ]

        });

    })

    .catch(error => {
        console.error("Error fetching match data:", error);
    });



fetch("/api/matches_won_by_team/")

    .then(response => response.json())

    .then(data => {

        const seasonSelect = document.getElementById("season-select");

        // Get all available seasons
        const seasons = Object.keys(data);

        // Create dropdown options
        seasons.forEach(season => {

            const option = document.createElement("option");

            option.value = season;
            option.textContent = season;

            seasonSelect.appendChild(option);

        });

        // Function to display chart for selected season
        function displayWinsChart(season) {

            const teams = Object.keys(data[season]);

            const wins = Object.values(data[season]);

            
            Highcharts.chart("wins-chart", {

                chart: {
                    type: "column"
                },

                title: {
                    text: `IPL Team Wins - ${season}`
                },

                xAxis: {
                    categories: teams,
                    title: {
                        text: "Teams"
                    }
                },

                yAxis: {
                    min: 0,
                    title: {
                        text: "Matches Won"
                    }
                },

                series: [
                    {
                        name: "Matches Won",
                        data: wins
                    }
                ]

            });


        }

        // Display first season by default
        displayWinsChart(seasons[0]);

        // Update chart when dropdown changes
        seasonSelect.addEventListener("change", function () {

            displayWinsChart(this.value);

        });

    })

    .catch(error => {
        console.error("Error fetching team wins:", error);
    });





fetch("/api/extra_runs_conceded/")

    .then(response => response.json())

    .then(data => {

        // Convert API dictionary into Highcharts pie chart data
        const chartData = Object.entries(data).map(
            ([team, runs]) => ({
                name: team,
                y: runs
            })
        );

        Highcharts.chart("extras-chart", {

            chart: {
                type: "pie"
            },

            title: {
                text: "Extra Runs Conceded by Teams - 2016"
            },

            tooltip: {
                pointFormat: "<b>{point.y}</b> extra runs"
            },

            plotOptions: {
                pie: {
                    allowPointSelect: true,
                    cursor: "pointer",
                    dataLabels: {
                        enabled: true,
                        format: "{point.name}: {point.y}"
                    }
                }
            },

            series: [
                {
                    name: "Extra Runs",
                    colorByPoint: true,
                    data: chartData
                }
            ]

        });

    })

    .catch(error => {
        console.error("Error fetching extra runs:", error);
    });



fetch("/api/top_economical_bowlers/")

    .then(response => response.json())

    .then(data => {

        const bowlers = data.map(item => item.bowler);

        const economyRates = data.map(
            item => Number(item.economy.toFixed(2))
        );

        Highcharts.chart("economy-chart", {

            chart: {
                type: "column"
            },

            title: {
                text: "Top 10 Economical Bowlers - 2015"
            },

            xAxis: {
                categories: bowlers,
                title: {
                    text: "Bowlers"
                }
            },

            yAxis: {
                min: 0,
                title: {
                    text: "Economy Rate"
                }
            },

            tooltip: {
                pointFormat: "Economy: <b>{point.y:.2f}</b>"
            },

            series: [
                {
                    name: "Economy Rate",
                    data: economyRates
                }
            ]

        });

    })

    .catch(error => {
        console.error("Error fetching economy data:", error);
    });
