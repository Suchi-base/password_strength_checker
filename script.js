const passwordInput = document.getElementById('password');
const meterBar = document.getElementById('meter-bar');
const strengthText = document.getElementById('strength-text');
const feedbackSection = document.getElementById('feedback-section');
const feedbackList = document.getElementById('feedback-list');
const alternativeText = document.getElementById('alternative-text');

passwordInput.addEventListener('input', () => {
    const password = passwordInput.value;
    
    // Reset if input is cleared
    if (password === "") {
        meterBar.style.width = "0%";
        strengthText.innerText = "Strength: Empty";
        feedbackSection.classList.add('hidden');
        return;
    }

    let score = 0;
    let feedback = [];

    // 1. Length Check
    if (password.length >= 12) {
        score += 2;
    } else if (password.length >= 8) {
        score += 1;
    } else {
        feedback.push("Make it at least 8 characters long.");
    }

    // 2. Complexity Checks using Javascript Regex
    if (/[A-Z]/.test(password)) {
        score += 1;
    } else {
        feedback.push("Add an uppercase letter (A-Z).");
    }

    if (/[a-z]/.test(password)) {
        score += 1;
    } else {
        feedback.push("Add a lowercase letter (a-z).");
    }

    if (/\d/.test(password)) {
        score += 1;
    } else {
        feedback.push("Add a number (0-9).");
    }

    if (/[!@#$%^&*(),.?":{}|<>_+-]/.test(password)) {
        score += 1;
    } else {
        feedback.push("Add a special character (like @, #, $).");
    }

    // Update UI based on score
    feedbackList.innerHTML = ""; // Clear old feedback
    feedbackSection.classList.remove('hidden');

    if (score <= 2) {
        meterBar.style.width = "33%";
        meterBar.style.backgroundColor = "#ef4444"; // Red
        strengthText.innerText = "Strength: WEAK";
        strengthText.style.color = "#ef4444";
    } else if (score >= 3 && score < 5) {
        meterBar.style.width = "66%";
        meterBar.style.backgroundColor = "#f59e0b"; // Orange/Yellow
        strengthText.innerText = "Strength: MEDIUM";
        strengthText.style.color = "#f59e0b";
    } else {
        meterBar.style.width = "100%";
        meterBar.style.backgroundColor = "#22c55e"; // Green
        strengthText.innerText = "Strength: STRONG";
        strengthText.style.color = "#22c55e";
        feedbackSection.classList.add('hidden'); // Hide feedback panel if strong
    }

    // Populate feedback list if weak/medium
    if (score < 5) {
        feedback.forEach(item => {
            const li = document.createElement('li');
            li.innerText = item;
            feedbackList.appendChild(li);
        });
        // Show smart generated alternative
        alternativeText.innerText = generateAlternative(password);
    }
});

// Generates a smart fix for their bad password
function generateAlternative(pass) {
    let alt = pass;
    if (!/[A-Z]/.test(alt)) alt += "K";
    if (!/[a-z]/.test(alt)) alt += "e";
    if (!/\d/.test(alt)) alt += "9";
    if (!/[!@#$%^&*(),.?":{}|<>_+-]/.test(alt)) alt += "#";
    while (alt.length < 12) {
        alt += "x2!";
    }
    return alt;
}
const togglePassword = document.getElementById('toggle-password');

togglePassword.addEventListener('click', () => {
    // Check the current state of the text field
    const currentType = passwordInput.getAttribute('type');
    
    if (currentType === 'password') {
        passwordInput.setAttribute('type', 'text');
        togglePassword.innerText = '👁️'; // Change eye icon to a closed-eye emoji
    } else {
        passwordInput.setAttribute('type', 'password');
        togglePassword.innerText = '👁️'; // Change it back to an open eye
    }
});
