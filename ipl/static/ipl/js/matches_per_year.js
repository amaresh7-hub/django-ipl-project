
// Fetch matches per year

fetch("/api/matches_per_year/")
    .then(response => response.json())
    .then(data => {

        const years = data.map(item => item.season);

        const matches = data.map(item => item.total_matches);

        Highcharts.chart("matches-chart", {

            chart: {
                type: "column"
            },

            title: {
                text: "IPL Matches Per Season"
            },

            xAxis: {
                categories: years,
                title: {
                    text: "IPL Season"
                }
            },

            yAxis: {
                title: {
                    text: "Number of Matches"
                }
            },

            series: [{
                name: "Matches",
                data: matches
            }]

        });

    })
    .catch(error => console.error(error));
