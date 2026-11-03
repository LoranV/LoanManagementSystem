function toggleAuthForm(showRegistration) {
    const loginPanel = document.getElementById("login-panel");
    const registerPanel = document.getElementById("register-panel");

    loginPanel.style.visibility = showRegistration ? "hidden" : "visible";
    registerPanel.style.visibility = showRegistration ? "visible" : "hidden";

    const firstInput = document.getElementById(
        showRegistration ? "register-name" : "login-email"
    );
    firstInput.focus();
}

document.getElementById("show-register").addEventListener("click", function () {
    toggleAuthForm(true);
});

document.getElementById("show-login").addEventListener("click", function () {
    toggleAuthForm(false);
});
