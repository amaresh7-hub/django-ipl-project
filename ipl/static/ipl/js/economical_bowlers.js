
// Fetch top 10 economical bowlers in 2015

fetch("/api/top_economical_bowlers/")
    .then(response => response.json())
    .then(data => {

        const bowlers = data.map(item => item.bowler);

        const economy = data.map(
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

            series: [{
                name: "Economy Rate",
                data: economy
            }]

        });

    })
    .catch(error => console.error(error));
