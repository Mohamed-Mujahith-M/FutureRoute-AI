let chartInstance = null;

async function uploadResume() {

    const fileInput = document.getElementById("resumeFile");

    const file = fileInput.files[0];

    if (!file) {

        alert("Please select a file");

        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    const response = await fetch(

        "https://futureroute-ai.onrender.com/upload-resume/",

        {
            method: "POST",

            body: formData
        }
    );

    const data = await response.json();

    let output = "";

    data.recommended_careers.forEach(career => {

        output += `

            <div class="career-card">

                <h3>${career.career}</h3>

                <p>
                    <strong>Match:</strong>
                    ${career.match_percentage}%
                </p>

                <p>
                    <strong>Matched Skills:</strong>
                    ${career.matched_skills.join(", ")}
                </p>

                <p>
                    <strong>Missing Skills:</strong>
                    ${career.missing_skills.join(", ")}
                </p>

            </div>
        `;
    });

    // Resume Score
    let resumeScore = data.skills_found.length * 15;

    if (resumeScore > 100) {

        resumeScore = 100;
    }

    // Dashboard Update
    document.getElementById("scoreBox").innerHTML = `
        ${resumeScore}/100
    `;

    document.getElementById("skillsBox").innerHTML = `
        ${data.skills_found.join(", ")}
    `;

    document.getElementById("topCareer").innerHTML = `
        ${data.recommended_careers[0].career}
    `;

    // Result Cards
    document.getElementById("result").innerHTML = output;

    // Chart
    const ctx = document.getElementById("skillChart");

    // Destroy old chart
    if (chartInstance) {

        chartInstance.destroy();
    }

    // Create new chart
    chartInstance = new Chart(ctx, {

        type: "bar",

        data: {

            labels: data.recommended_careers.map(
                career => career.career
            ),

            datasets: [{

                label: "Career Match %",

                data: data.recommended_careers.map(
                    career => career.match_percentage
                ),

                backgroundColor: [
                    "#3b82f6",
                    "#8b5cf6",
                    "#22c55e",
                    "#f59e0b",
                    "#ef4444"
                ]
            }]
        },

        options: {

            responsive: true,

            plugins: {

                legend: {

                    labels: {

                        color: "white"
                    }
                }
            },

            scales: {

                y: {

                    ticks: {

                        color: "white"
                    }
                },

                x: {

                    ticks: {

                        color: "white"
                    }
                }
            }
        }
    });
}
