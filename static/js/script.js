
const menuToggle = document.getElementById("menuToggle");
const sidebar = document.getElementById("sidebar");

// Mobile Sidebar Toggle
if (menuToggle && sidebar) {
    menuToggle.addEventListener("click", function () {
        sidebar.classList.toggle("show");
    });
}
