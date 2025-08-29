function goBack(){
    window.history.back();
}
document.addEventListener('DOMContentLoaded', function () {
    // Simulated data for tenders
    const tenderData = [
        { id: 1, title: 'Construction of Bridge', status: 'Open' },
        { id: 2, title: 'Road Repairing', status: 'Open' },
        { id: 3, title: 'Office Building', status: 'Open' },
        { id: 4, title: 'Water Supply', status: 'Open' },
        { id: 5, title: 'Building Renovation', status: 'Open' },
        { id: 6, title: 'Infrastructure Expansion', status: 'Open' },
        { id: 7, title: 'Power Plant', status: 'Open' },
        { id: 8, title: 'Bridge Construction', status: 'Closed' },
        { id: 9, title: 'Road Extension', status: 'Open' },
        { id: 10, title: 'Water Pipeline', status: 'Closed' }
    ];

    // Process data for the chart
    const tenderStatusCount = {
        Open: 0,
        Closed: 0,
    };

    tenderData.forEach(tender => {
        if (tender.status === 'Open') {
            tenderStatusCount.Open++;
        } else if (tender.status === 'Closed') {
            tenderStatusCount.Closed++;
        }
    });

    // Render the chart
    const ctx = document.getElementById('tenderChart').getContext('2d');
    const tenderChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Open', 'Closed'],
            datasets: [{
                label: 'Tender Status',
                data: [tenderStatusCount.Open, tenderStatusCount.Closed],
                backgroundColor: ['#1abc9c', '#e74c3c'],
                borderColor: ['#16a085', '#c0392b'],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
});
