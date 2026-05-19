Chart.defaults.font.family = 'Inter';
Chart.defaults.color = '#94a3b8';
Chart.defaults.plugins.legend.labels.usePointStyle = true;


// =====================
// GLOBAL STYLE FIX
// =====================
const gridColor = 'rgba(148, 163, 184, 0.12)';

const commonOptions = {
    responsive: true,
    plugins: {
        legend: {
            position: 'top',
            labels: {
                color: '#cbd5e1',
                boxWidth: 10,
                padding: 15
            }
        },
        tooltip: {
            backgroundColor: 'rgba(15, 23, 42, 0.9)',
            titleColor: '#fff',
            bodyColor: '#cbd5e1',
            borderColor: 'rgba(148,163,184,0.2)',
            borderWidth: 1
        }
    },
    scales: {
        x: {
            grid: { display: false },
            ticks: { color: '#94a3b8' }
        },
        y: {
            grid: { color: gridColor },
            ticks: { color: '#94a3b8' }
        }
    }
};


// =====================
// FOLLOWERS (gradient line)
// =====================

const followersCtx = document.getElementById('followersChart');

const gradient = followersCtx.getContext('2d').createLinearGradient(0, 0, 0, 300);
gradient.addColorStop(0, 'rgba(96,165,250,0.35)');
gradient.addColorStop(1, 'rgba(96,165,250,0)');

new Chart(followersCtx, {
    type: 'line',
    data: {
        labels: ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн'],
        datasets: [{
            label: 'Подписчики',
            data: [2100, 2600, 3100, 3900, 4700, 5240],
            borderColor: '#60a5fa',
            backgroundColor: gradient,
            fill: true,
            borderWidth: 3,
            tension: 0.45,
            pointRadius: 3,
            pointHoverRadius: 6,
            pointBackgroundColor: '#60a5fa'
        }]
    },
    options: commonOptions
});


// =====================
// CONTENT (clean doughnut)
// =====================

new Chart(document.getElementById('contentChart'), {
    type: 'doughnut',
    data: {
        labels: ['Reels', 'Фото', 'Stories'],
        datasets: [{
            data: [45, 35, 20],
            backgroundColor: [
                '#60a5fa',
                '#a78bfa',
                '#34d399'
            ],
            borderWidth: 0,
            hoverOffset: 8
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: 'bottom',
                labels: {
                    color: '#94a3b8'
                }
            }
        }
    }
});


// =====================
// REVIEWS (modern bars)
// =====================

new Chart(document.getElementById('reviewsChart'), {
    type: 'bar',
    data: {
        labels: ['Янв', 'Фев', 'Мар', 'Апр', 'Май'],
        datasets: [{
            label: 'Отзывы',
            data: [12, 18, 22, 29, 34],
            backgroundColor: 'rgba(52, 211, 153, 0.7)',
            borderRadius: 10,
            barThickness: 28
        }]
    },
    options: commonOptions
});


// =====================
// RATING (smooth trend line)
// =====================

new Chart(document.getElementById('ratingChart'), {
    type: 'line',
    data: {
        labels: ['Янв', 'Фев', 'Мар', 'Апр', 'Май'],
        datasets: [{
            label: 'Рейтинг',
            data: [4.1, 4.2, 4.3, 4.4, 4.5],
            borderColor: '#fbbf24',
            backgroundColor: 'rgba(251,191,36,0.15)',
            fill: true,
            borderWidth: 3,
            tension: 0.45,
            pointRadius: 3,
            pointHoverRadius: 6,
            pointBackgroundColor: '#fbbf24'
        }]
    },
    options: commonOptions
});


// =====================
// COMPETITORS (clean radar)
// =====================

new Chart(document.getElementById('competitorsChart'), {
    type: 'radar',
    data: {
        labels: ['Подписчики', 'ER', 'Отзывы', 'Рейтинг', 'Контент'],
        datasets: [
            {
                label: 'Ваш колледж',
                data: [70, 75, 80, 88, 82],
                borderColor: '#60a5fa',
                backgroundColor: 'rgba(96,165,250,0.15)',
                pointBackgroundColor: '#60a5fa'
            },
            {
                label: 'Конкуренты',
                data: [80, 65, 72, 95, 88],
                borderColor: '#f87171',
                backgroundColor: 'rgba(248,113,113,0.12)',
                pointBackgroundColor: '#f87171'
            }
        ]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                labels: {
                    color: '#94a3b8'
                }
            }
        },
        scales: {
            r: {
                grid: {
                    color: 'rgba(148,163,184,0.12)'
                },
                angleLines: {
                    color: 'rgba(148,163,184,0.12)'
                },
                ticks: {
                    display: false
                },
                pointLabels: {
                    color: '#94a3b8'
                }
            }
        }
    }
});