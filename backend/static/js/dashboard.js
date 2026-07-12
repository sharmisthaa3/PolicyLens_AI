document.addEventListener("DOMContentLoaded", () => {

    const data = document.getElementById("dashboard-data");

    if (!data) return;

    const conflicts = Number(data.dataset.conflicts);
    const duplicates = Number(data.dataset.duplicates);
    const stale = Number(data.dataset.stale);
    const score = Number(data.dataset.score);

    // Summary Chart

    const summaryCanvas = document.getElementById("summaryChart");

    if (summaryCanvas) {

        new Chart(summaryCanvas, {

            type: "bar",

            data: {

                labels: [

                    "Conflicts",

                    "Duplicates",

                    "Stale"

                ],

                datasets: [{

                    label: "Policies",

                    data: [

                        conflicts,

                        duplicates,

                        stale

                    ]

                }]

            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                scales: {

                    y: {

                        beginAtZero: true

                    }

                }

            }

        });

    }

    // Compliance Chart

    const complianceCanvas = document.getElementById("complianceChart");

    if (complianceCanvas) {

        new Chart(complianceCanvas, {

            type: "doughnut",

            data: {

                labels: [

                    "Compliance",

                    "Remaining"

                ],

                datasets: [{

                    data: [

                        score,

                        100 - score

                    ]

                }]

            },

            options: {

                responsive: true,

                maintainAspectRatio: false

            }

        });

    }

});