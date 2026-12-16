
/* =================================
   SHARED PROFILE MENU
   UC MERCED CPU SCHEDULER
================================= */

console.log("Profile menu script loaded.");

function initializeProfileMenu() {

    const profileMenu = document.getElementById("profile-menu");
    const profileButton = document.getElementById("profile-button");
    const profileDropdown = document.getElementById("profile-dropdown");

    // This page does not have a profile menu
    if (!profileMenu || !profileButton || !profileDropdown) {
        console.log("No profile menu found on this page.");
        return;
    }

    console.log("Profile menu initialized successfully.");

    // Make sure dropdown starts closed
    profileDropdown.hidden = true;
    profileButton.setAttribute("aria-expanded", "false");

    // Toggle dropdown
    profileButton.addEventListener("click", function(event) {

        event.preventDefault();
        event.stopPropagation();

        const isOpen = !profileDropdown.hidden;

        profileDropdown.hidden = isOpen;

        profileButton.setAttribute(
            "aria-expanded",
            String(!isOpen)
        );

        console.log(
            "Profile menu:",
            isOpen ? "closed" : "opened"
        );

    });

    // Prevent clicks inside dropdown from bubbling
    profileDropdown.addEventListener("click", function(event) {
        event.stopPropagation();
    });

    // Close when clicking outside
    document.addEventListener("click", function(event) {

        if (!profileMenu.contains(event.target)) {

            profileDropdown.hidden = true;

            profileButton.setAttribute(
                "aria-expanded",
                "false"
            );

        }

    });

    // Close with Escape
    document.addEventListener("keydown", function(event) {

        if (event.key === "Escape" && !profileDropdown.hidden) {

            profileDropdown.hidden = true;

            profileButton.setAttribute(
                "aria-expanded",
                "false"
            );

            profileButton.focus();

        }

    });

}

// Wait until HTML is ready
if (document.readyState === "loading") {

    document.addEventListener(
        "DOMContentLoaded",
        initializeProfileMenu
    );

} else {

    initializeProfileMenu();

}
