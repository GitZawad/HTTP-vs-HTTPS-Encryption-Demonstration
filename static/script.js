
console.log("HTTP vs HTTPS Demonstrator loaded successfully.");

document.querySelectorAll("form").forEach((form) => {
    form.addEventListener("submit", () => {
        console.log("Submitting network security test request...");
    });
});
