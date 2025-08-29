document.getElementById('signup-form').addEventListener('submit', function(event) {
    event.preventDefault();

    // Clear previous error message
    document.getElementById('error-message').textContent = '';

    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const number = document.getElementById('number').value;
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirm-password').value;

    const emailRegex = /^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}$/;
    if(!name === ""){
        document.getElementById('error-message').textContent = 'name must be filled!';
        return;
    }
    if (!emailRegex.test(email)) {
        document.getElementById('error-message').textContent = 'Please enter a valid email address!';
        return;
    }
    if(!number === ""){
         document.getElementById('error-message').textContent = 'number must be 10 letters long!';
    }
    // Validate if passwords match
    if (password !== confirmPassword) {
        document.getElementById('error-message').textContent = 'Passwords do not match!';
        return;
    }

    // Display a success message (You can modify this to save the data or make an API call)
    alert('Sign up successful!');
    window.href.location = '/index';
    // You can reset the form if needed
    // document.getElementById('signup-form').reset();
});
