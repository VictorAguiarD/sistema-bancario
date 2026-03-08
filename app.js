// Configuration for Chart.js default styling
Chart.defaults.color = '#94a3b8';
Chart.defaults.font.family = "'Inter', sans-serif";
Chart.defaults.scale.grid.color = 'rgba(255, 255, 255, 0.05)';

// Modern Color Palette
const colors = {
    blue: ['#3b82f6', '#60a5fa', '#93c5fd', '#bfdbfe'],
    green: ['#22c55e', '#4ade80', '#86efac', '#bbf7d0'],
    purple: ['#8b5cf6', '#a78bfa', '#c4b5fd', '#ddd6fe'],
    orange: ['#f59e0b', '#fbbf24', '#fcd34d', '#fde68a'],
    red: ['#ef4444', '#f87171', '#fca5a5', '#fecaca']
};

document.addEventListener('DOMContentLoaded', () => {
    fetchDataAndRender();
});

async function fetchDataAndRender() {
    try {
        const response = await fetch('dashboard_data.json');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();

        // Update Metrics
        animateValue(document.getElementById('total-subscribers'), 0, data.summary.totalSubscribers, 1500);
        animateValue(document.getElementById('total-revenue'), 0, data.summary.totalRevenue, 1500, true);
        animateValue(document.getElementById('ea-play'), 0, data.summary.eaPlaySubscribers, 1500);
        animateValue(document.getElementById('minecraft'), 0, data.summary.minecraftSubscribers, 1500);

        // Render Charts
        renderPlanChart(data.charts.planDistribution);
        renderRevenueChart(data.charts.revenueByPlan);
        renderSignupsChart(data.charts.monthlySignups);
        renderSubTypeChart(data.charts.subscriptionTypeDistribution);
        renderAutoRenewalChart(data.charts.autoRenewal);

    } catch (error) {
        console.error('Error loading dashboard data:', error);
        alert("Error loading data. Are you running an HTTP server? Browsers block local JSON file reads via file:// protocol.");
    }
}

function animateValue(obj, start, end, duration, isCurrency = false) {
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        const currentScore = Math.floor(progress * (end - start) + start);

        if (isCurrency) {
            obj.innerHTML = '$' + currentScore.toLocaleString();
        } else {
            obj.innerHTML = currentScore.toLocaleString();
        }

        if (progress < 1) {
            window.requestAnimationFrame(step);
        } else {
            // Ensure exact final value
            if (isCurrency) {
                obj.innerHTML = '$' + end.toLocaleString();
            } else {
                obj.innerHTML = end.toLocaleString();
            }
        }
    };
    window.requestAnimationFrame(step);
}

// Chart Renderers
function renderPlanChart(planData) {
    const ctx = document.getElementById('planChart').getContext('2d');
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: Object.keys(planData),
            datasets: [{
                data: Object.values(planData),
                backgroundColor: [colors.blue[0], colors.purple[0], colors.orange[0], colors.green[0]],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'right' }
            },
            cutout: '70%'
        }
    });
}

function renderRevenueChart(revenueData) {
    const ctx = document.getElementById('revenueChart').getContext('2d');

    // Create gradient
    let gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(34, 197, 94, 0.5)'); // green
    gradient.addColorStop(1, 'rgba(34, 197, 94, 0.0)');

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(revenueData),
            datasets: [{
                label: 'Revenue ($)',
                data: Object.values(revenueData),
                backgroundColor: gradient,
                borderColor: colors.green[0],
                borderWidth: 2,
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: { beginAtZero: true }
            }
        }
    });
}

function renderSignupsChart(signupsData) {
    const ctx = document.getElementById('signupsChart').getContext('2d');

    // Create gradient
    let gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(59, 130, 246, 0.5)'); // blue
    gradient.addColorStop(1, 'rgba(59, 130, 246, 0.0)');

    // Sort dates
    const sortedKeys = Object.keys(signupsData).sort();
    const sortedData = sortedKeys.map(k => signupsData[k]);

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: sortedKeys,
            datasets: [{
                label: 'New Subscribers',
                data: sortedData,
                backgroundColor: gradient,
                borderColor: colors.blue[0],
                borderWidth: 3,
                fill: true,
                tension: 0.4, // Smooth curves
                pointBackgroundColor: colors.blue[0],
                pointRadius: 4,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: { beginAtZero: true }
            },
            interaction: {
                intersect: false,
                mode: 'index',
            },
        }
    });
}

function renderSubTypeChart(typeData) {
    const ctx = document.getElementById('subTypeChart').getContext('2d');
    new Chart(ctx, {
        type: 'pie',
        data: {
            labels: Object.keys(typeData),
            datasets: [{
                data: Object.values(typeData),
                backgroundColor: [colors.purple[0], colors.orange[0], colors.blue[1]],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'bottom' }
            }
        }
    });
}

function renderAutoRenewalChart(renewalData) {
    const ctx = document.getElementById('autoRenewalChart').getContext('2d');
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: Object.keys(renewalData),
            datasets: [{
                data: Object.values(renewalData),
                backgroundColor: [colors.green[0], colors.red[0]],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'bottom' }
            },
            cutout: '60%'
        }
    });
}
