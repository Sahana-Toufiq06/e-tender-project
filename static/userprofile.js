// Function to handle Profile Picture Change
document.getElementById("profile-photo-input").addEventListener("change", function(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            document.getElementById("profile-photo").src = e.target.result;
        }
        reader.readAsDataURL(file);
    }
});

// Function to Handle Form Submission (Updating Profile Info)
document.getElementById("profile-form").addEventListener("submit", function(event) {
    event.preventDefault(); // Prevent page reload on form submission

    const username = document.getElementById("username").value;
    const email = document.getElementById("email").value;
    const bio = document.getElementById("bio").value;

    // Save the updated info locally or send to the server (This is just for demo)
    alert(`Profile Updated! \nName: ${username} \nEmail: ${email} \nBio: ${bio}`);
    
    // Optionally, here you can send the data to a server via an API request (using AJAX or Fetch API)
    // Example: 
    // fetch('/update-profile', {
    //     method: 'POST',
    //     body: JSON.stringify({ username, email, bio }),
    //     headers: { 'Content-Type': 'application/json' }
    // })
    // .then(response => response.json())
    // .then(data => console.log(data));
});
