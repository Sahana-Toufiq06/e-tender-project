
document.getElementById('signup-form').addEventListener('submit', function(event) {
    event.preventDefault();

    // Clear previous error message
    document.getElementById('error-message').textContent = '';

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    if(username === "") {
        document.getElementById('error-message').textContent = 'name must be filled!';
        return;
    }
    if(password === "") {
        document.getElementById('error-message').textContent = 'please enter the password!';
        return;
    }

    // Validate if passwords match
    // Display a success message (You can modify this to save the data or make an API call)
    alert('login successful!');
    window.location.href = '/index';

    // You can reset the form if needed
    // document.getElementById('signup-form').reset();
});
// document.querySelector('form').addEventListener('submit', function(event) {
//     // Optionally, prevent the default form submission for debugging
//     // event.preventDefault();
    
//     console.log('Form submitted');
//     console.log('Username:', document.getElementById('username').value);
//     console.log('Password:', document.getElementById('password').value);
// });
