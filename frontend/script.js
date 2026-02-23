document.getElementById('predictBtn').addEventListener('click', async () => {
    const fileInput = document.getElementById('csvFile');
    if (!fileInput.files.length) {
        alert("Please select a CSV file.");
        return;
    }

    const file = fileInput.files[0];

    try {
        const formData = new FormData();
        formData.append("file", file);

        // Send CSV to FastAPI
        const response = await fetch('http://127.0.0.1:8000/predict_csv', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            alert("Error: " + errorData.detail);
            return;
        }

        const data = await response.json();

        // Populate table
        const tbody = document.querySelector('#predTable tbody');
        tbody.innerHTML = '';
        const labels = [];
        const values = [];

        data.forEach(row => {
            labels.push(row.component_id);
            values.push(row.predicted_remaining_life);
            const tr = document.createElement('tr');
            tr.innerHTML = `<td>${row.component_id}</td><td>${row.predicted_remaining_life.toFixed(2)}</td>`;
            tbody.appendChild(tr);
        });

        // Render chart
        const ctx = document.getElementById('lifeChart').getContext('2d');
        if(window.lifeChartInstance) window.lifeChartInstance.destroy(); // remove old chart
        window.lifeChartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Predicted Remaining Life',
                    data: values,
                    backgroundColor: values.map(v => v < 1 ? 'red' : 'green')
                }]
            },
            options: {
                responsive: true,
                plugins: { legend: { display: false } },
                scales: { y: { beginAtZero: true } }
            }
        });

    } catch (err) {
        console.error(err);
        alert("Error sending CSV to API.");
    }
});