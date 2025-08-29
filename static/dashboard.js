// Simulated data for the user dashboard
const notifications = [
    "New tender available for bidding: Tender #123",
    "Bid submission deadline approaching for Tender #456",
    "New message from the buyer regarding Tender #789"
  ];
  
  const activeTenders = [
    "Tender #123: Building Construction Project",
    "Tender #456: Software Development Contract",
    "Tender #789: Office Equipment Supply"
  ];
  
  const recentBids = [
    "Tender #123: Bid Submitted on 2025-03-09",
    "Tender #456: Bid Submitted on 2025-03-08",
    "Tender #789: Bid Submitted on 2025-03-07"
  ];
  
  const activityLog = [
    "Bid submitted for Tender #123",
    "Viewed Tender #456 details",
    "Bid submitted for Tender #789"
  ];
  
  // Simulated data for the bids submitted by category (pie chart)
  const bidCategories = {
    "Construction": 10,  // Number of bids in the construction category
    "IT": 15,      // Number of bids in the software category
    "Maintainance": 7,       // Number of bids in the supplies category
    "Expansion": 5           // Number of bids in other categories
  };
  
  // Function to populate the content in the dashboard
  function populateDashboard() {
    // Populate Notifications
    const notificationList = document.getElementById("notification-list");
    notifications.forEach(notification => {
      const li = document.createElement("li");
      li.textContent = notification;
      notificationList.appendChild(li);
    });
  
    // Populate Active Tenders
    const activeTendersList = document.getElementById("active-tenders-list");
    activeTenders.forEach(tender => {
      const li = document.createElement("li");
      li.textContent = tender;
      activeTendersList.appendChild(li);
    });
  
    // Populate Recent Bids
    const recentBidsList = document.getElementById("recent-bids-list");
    recentBids.forEach(bid => {
      const li = document.createElement("li");
      li.textContent = bid;
      recentBidsList.appendChild(li);
    });
  
    // Populate Activity Log
    const activityLogList = document.getElementById("activity-log-list");
    activityLog.forEach(activity => {
      const li = document.createElement("li");
      li.textContent = activity;
      activityLogList.appendChild(li);
    });
  
    // Render the pie chart
    renderBidCategoryPieChart();
  }
  
  // Function to render the pie chart using Chart.js
  function renderBidCategoryPieChart() {
    const ctx = document.getElementById('bidPieChart').getContext('2d');
    new Chart(ctx, {
      type: 'pie',
      data: {
        labels: Object.keys(bidCategories),  // Categories of bids
        datasets: [{
          label: 'Bids by Category',
          data: Object.values(bidCategories),  // Number of bids per category
          backgroundColor: [
            'rgba(255, 99, 132, 0.6)', // Red
            'rgba(54, 162, 235, 0.6)', // Blue
            'rgba(255, 206, 86, 0.6)', // Yellow
            'rgba(75, 192, 192, 0.6)'  // Green
          ],
          borderColor: [
            'rgba(255, 99, 132, 1)',
            'rgba(54, 162, 235, 1)',
            'rgba(255, 206, 86, 1)',
            'rgba(75, 192, 192, 1)'
          ],
          borderWidth: 1
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: {
            position: 'top',
          },
          tooltip: {
            callbacks: {
              label: function(tooltipItem) {
                return tooltipItem.label + ': ' + tooltipItem.raw + ' bids';
              }
            }
          }
        }
      }
    });
  }
  
  // Call the function to populate the dashboard when the page loads
  document.addEventListener("DOMContentLoaded", populateDashboard);
  