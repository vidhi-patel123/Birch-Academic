// Wait until the DOM is fully loaded
document.addEventListener("DOMContentLoaded", function () {
  // Get all sidebar links
  var sidebarLinks = document.querySelectorAll(".sidebar-navigation-link");

  // Add click event to each link
  sidebarLinks.forEach(function (link) {
    link.addEventListener("click", function (event) {
      // Remove 'is-selected' class from all links
      sidebarLinks.forEach(function (link) {
        link.classList.remove("is-selected");
      });

      // Add 'is-selected' class to the clicked link
      this.classList.add("is-selected");
    });
  });
});
