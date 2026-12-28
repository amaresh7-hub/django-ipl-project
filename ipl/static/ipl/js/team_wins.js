
// Fetch team wins across all seasons

fetch("/api/matches_won_by_team/")
    .then(response => response.json())
    .then(data => {

        const seasons = Object.keys(data).sort(
            (a, b) => Number(a) - Number(b)
        );

        const teams = new Set();

        Object.values(data).forEach(season => {
            Object.keys(season).forEach(team => teams.add(team));
        });

        const series = Array.from(teams).map(team => ({
            name: team,
            data: seasons.map(season => data[season][team] || 0)
        }));

        Highcharts.chart("wins-chart", {

            chart: {
                type: "column",
                height: 600
            },

            title: {
                text: "IPL Team Wins Across All Seasons"
            },

            xAxis: {
                categories: seasons,
                title: {
                    text: "IPL Season"
                }
            },

            yAxis: {
                min: 0,
                title: {
                    text: "Matches Won"
                }
            },

            legend: {
                layout: "vertical",
                align: "right",
                verticalAlign: "middle"
            },

            plotOptions: {
                column: {
                    stacking: "normal"
                }
            },

            series: series

        });

    })
    .catch(error => console.error(error));
