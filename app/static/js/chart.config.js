document.addEventListener('DOMContentLoaded', () => {
    const chartDataElement = document.getElementById('chartData');
    
    if (!chartDataElement) return;

    const rawData = JSON.parse(chartDataElement.textContent);
    
    const labels = rawData.map(item => item.date);
    const buyingData = rawData.map(item => item.buying);
    const sellingData = rawData.map(item => item.selling);

    const ctx = document.getElementById('exchangeChart').getContext('2d');
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Alış Fiyatı (₺)',
                    data: buyingData,
                    borderColor: '#38bdf8', // Neon mavi
                    backgroundColor: 'rgba(56, 189, 248, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                },
                {
                    label: 'Satış Fiyatı (₺)',
                    data: sellingData,
                    borderColor: '#10b981', // Yeşil
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }
            ]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: { color: '#f8fafc' }
                }
            },
            scales: {
                x: {
                    ticks: { color: '#94a3b8' },
                    grid: { color: 'rgba(255,255,255,0.05)' }
                },
                y: {
                    ticks: { color: '#94a3b8' },
                    grid: { color: 'rgba(255,255,255,0.05)' }
                }
            }
        }
    });
});