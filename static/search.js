// Sample tender data (this would normally come from your database)
const tenders = [
    { title: "Building a New Bridge", category: "Construction", location: "Bengaluru", deadline: "2025-05-01", description: "Construction of a new bridge connecting the city." },
    { title: "Road maintainance", category: "Maintainence", location: "Rameshwaram", deadline: "2025-04-15", description: "maintaining the road." },
    { title: "Office Furniture", category: "IT", location: "Shimoga", deadline: "2025-04-15", description: "Supply of office furnitures." },
    { title: "Shopping complex", category: "Construction", location: "Pondychery", deadline: "2025-04-15", description: "Construction of shopping complex well modernized." },
    { title: "Scientific Storage Godown", category: "Expansion", location: "Kochin", deadline: "2025-04-15", description: "expansion of scientific godown." },
    { title: "Namma Metro", category: "Construction", location: "Mysore", deadline: "2025-04-15", description: "construction of metro for fastest travel." },
    { title: "Airport expansion", category: "Expansion", location: "Hyderabad", deadline: "2025-04-15", description: "expansion of existing airport." },
    { title: "Railway station modernization", category: "Maintainence", location: "Mumbai", deadline: "2025-04-15", description: "maintaining the railway station with modernization." },
    { title: "Appartment", category: "Construction", location: "Bengaluru", deadline: "2025-04-15", description:"construction of appartment." },
];

// Function to display tenders in the table
function displayTenders(filteredTenders) {
    const tableBody = document.getElementById("tenderTableBody");
    tableBody.innerHTML = ""; // Clear the table body

    if (filteredTenders.length === 0) {
        tableBody.innerHTML = "<tr><td colspan='5'>No tenders found.</td></tr>";
        return;
    }

    filteredTenders.forEach(tender => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${tender.title}</td>
            <td>${tender.category}</td>
            <td>${tender.location}</td>
            <td>${tender.deadline}</td>
            <td>${tender.description}</td>
        `;
        tableBody.appendChild(row);
    });
}

// Function to filter tenders based on the search form
function filterTenders() {
    const keywords = document.getElementById("keywords").value.toLowerCase();
    const category = document.getElementById("category").value;
    const location = document.getElementById("location").value.toLowerCase();
    const deadline = document.getElementById("deadline").value;

    const filteredTenders = tenders.filter(tender => {
        const matchesKeywords = tender.title.toLowerCase().includes(keywords) || tender.description.toLowerCase().includes(keywords);
        const matchesCategory = category ? tender.category === category : true;
        const matchesLocation = location ? tender.location.toLowerCase().includes(location) : true;
        const matchesDeadline = deadline ? new Date(tender.deadline) <= new Date(deadline) : true;

        return matchesKeywords && matchesCategory && matchesLocation && matchesDeadline;
    });

    displayTenders(filteredTenders);
}

// Display all tenders initially
displayTenders(tenders);
