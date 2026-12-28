
// Fetch extra runs conceded by teams in 2016

fetch("/api/extra_runs_conceded/")
    .then(response => response.json())
    .then(data => {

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

            series: [{
                name: "Extra Runs",
                colorByPoint: true,
                data: chartData
            }]

        });

    })
    .catch(error => console.error(error));
