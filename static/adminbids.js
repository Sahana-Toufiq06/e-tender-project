// Sample hardcoded data for bids
const bidsData = [
    { user: "John Doe", tender: "Construction of Dam", bidAmount: 50000, bidDate: "2025-03-01" },
    { user: "Alice Smith", tender: "Vande Bharat Sleeper Trainsets", bidAmount: 75000, bidDate: "2025-03-02" },
    { user: "Bob Johnson", tender: "Harbour Construction", bidAmount: 100000, bidDate: "2025-03-03" },
    { user: "Emily Davis", tender: "Submarine Acquisition", bidAmount: 150000, bidDate: "2025-03-04" },
    { user: "Michael Lee", tender: "Airbus C-295 Aircraft", bidAmount: 200000, bidDate: "2025-03-05" }
];

// Function to populate the table with bid data
function loadBids() {
    const tableBody = document.getElementById("bidsTableBody");

    // Clear any existing rows
    tableBody.innerHTML = "";

    // Loop through each bid and create a new row
    bidsData.forEach(bid => {
        const row = document.createElement("tr");

        const userCell = document.createElement("td");
        userCell.textContent = bid.user;
        row.appendChild(userCell);

        const tenderCell = document.createElement("td");
        tenderCell.textContent = bid.tender;
        row.appendChild(tenderCell);

        const bidAmountCell = document.createElement("td");
        bidAmountCell.textContent = `$${bid.bidAmount.toLocaleString()}`;
        row.appendChild(bidAmountCell);

        const bidDateCell = document.createElement("td");
        bidDateCell.textContent = new Date(bid.bidDate).toLocaleDateString();
        row.appendChild(bidDateCell);

        // Append the new row to the table body
        tableBody.appendChild(row);
    });
}

// Call the function to load the bids when the page loads
window.onload = loadBids;
