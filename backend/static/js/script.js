<script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>;
function getPageList(totalPages, page, maxLength) {
  function range(start, end) {
    return Array.from(Array(end - start + 1), (_, i) => i + start);
  }

  var sideWidth = maxLength < 9 ? 1 : 2;
  var leftWidth = (maxLength - sideWidth * 2 - 3) >> 1;
  var rightWidth = (maxLength - sideWidth * 2 - 3) >> 1;

  if (totalPages <= maxLength) {
    return range(1, totalPages);
  }

  if (page <= maxLength - sideWidth - 1 - rightWidth) {
    return range(1, maxLength - sideWidth - 1).concat(
      0,
      range(totalPages - sideWidth + 1, totalPages)
    );
  }

  if (page >= totalPages - sideWidth - 1 - rightWidth) {
    return range(1, sideWidth).concat(
      0,
      range(totalPages - sideWidth - 1 - rightWidth - leftWidth, totalPages)
    );
  }

  return range(1, sideWidth).concat(
    0,
    range(page - leftWidth, page + rightWidth),
    0,
    range(totalPages - sideWidth + 1, totalPages)
  );
}

$(function () {
  var numberOfItems = $(".card-content .card").length;
  var limitPerPage = 3; //No. of cards to show per page
  var totalPages = Math.ceil(numberOfItems / limitPerPage);
  var paginationSize = 5; //pagination items to show
  var currentPage;

  function showPage(whichPage) {
    if (whichPage < 1 || whichPage > totalPages) return false;

    currentPage = whichPage;

    $(".card-content .card")
      .hide()
      .slice((currentPage - 1) * limitPerPage, currentPage * limitPerPage)
      .show();

    $(".pagination li").slice(1, -1).remove();

    getPageList(totalPages, currentPage, paginationSize).forEach((item) => {
      $("<li>")
        .addClass("page-item")
        .addClass(item ? "current-page" : "dots")
        .toggleClass("active", item === currentPage)
        .append(
          $("<a>")
            .addClass("page-link")
            .attr({ href: "javascript:void(0)" })
            .text(item || "...")
        )
        .insertBefore(".next-page");
    });

    $(".previous-page").toggleClass("disable", currentPage === 1);
    $(".next-page").toggleClass("disable", currentPage === totalPages);
    return true;
  }

  $(".pagination").append(
    $("<li>")
      .addClass("page-item")
      .addClass("previous-page")
      .append(
        $("<a>")
          .addClass("page-link")
          .attr({ href: "javascript:void(0)" })
          .text("Prev")
      ),
    $("<li>")
      .addClass("page-item")
      .addClass("next-page")
      .append(
        $("<a>")
          .addClass("page-link")
          .attr({ href: "javascript:void(0)" })
          .text("Next")
      )
  );

  $(".card-content").show();
  showPage(1);

  $(document).on(
    "click",
    ".pagination li.current-page:not(.active)",
    function () {
      return showPage(+$(this).text());
    }
  );

  $(".next-page").on("click", function () {
    return showPage(currentPage + 1);
  });

  $(".previous-page").on("click", function () {
    return showPage(currentPage - 1);
  });

  document.addEventListener("DOMContentLoaded", () => {
    const items = document.querySelectorAll(".section-item");
    items.forEach((item) => {
      const rowTitle = item.querySelector(".about-row-title");
      rowTitle.addEventListener("click", () => {
        const sectionContent = item.querySelector(".section-content");
        const openSection = item.querySelector(".open-section");
        const closeSection = item.querySelector(".close-section");
        sectionContent.classList.toggle("hidden");
        openSection.classList.toggle("hidden");
        closeSection.classList.toggle("hidden");
      });
    });
  });

  $(document).ready(function () {
    $(".toggle-section").on("click", function () {
      var content = $(this).closest(".section-item").find(".section-content");
      var openButton = $(this).closest(".section-item").find(".open-section");
      var closeButton = $(this).closest(".section-item").find(".close-section");

      content.slideToggle();
      openButton.toggle();
      closeButton.toggle();
    });
  });

  document.addEventListener("scroll", function () {
    const sections = document.querySelectorAll("section");
    const menuLinks = document.querySelectorAll(".policy-menu__link");

    let currentSection = "";

    sections.forEach((section) => {
      const sectionTop = section.offsetTop - 60; // Adjust if necessary
      const sectionBottom = sectionTop + section.offsetHeight;
      if (pageYOffset >= sectionTop && pageYOffset < sectionBottom) {
        currentSection = section.getAttribute("id");
      }
    });

    menuLinks.forEach((link) => {
      link.classList.remove("is-active");
      if (link.getAttribute("href") === `#${currentSection}`) {
        link.classList.add("is-active");
      }
    });
  });

  document.querySelectorAll(".policy-menu__link").forEach((link) => {
    link.addEventListener("click", function (event) {
      event.preventDefault();

      // Remove is-active class from all links
      document
        .querySelectorAll(".policy-menu__link")
        .forEach((l) => l.classList.remove("is-active"));

      // Add is-active class to the clicked link
      this.classList.add("is-active");

      // Scroll to the section smoothly
      document.querySelector(this.getAttribute("href")).scrollIntoView({
        behavior: "smooth",
      });
    });
  });

  $(document).ready(function () {
    // Handle filter selection
    $(".eapp-events-calendar-filter-item").click(function () {
      var filterType = $(this).text().toLowerCase(); // Get the selected filter type

      if (filterType === "all") {
        // Show all event items if "ALL" is selected
        $(".event-item").show();
      } else {
        // Hide all event items
        $(".event-item").hide();

        // Show only the event items matching the selected type
        $('.event-item[data-type="' + filterType + '"]').show();
      }

      // Update filter display
      $(".eapp-events-calendar-filter-currentText").text($(this).text());
    });
  });

  $(document).ready(function () {
    // Handle the click event on the volume links
    $(".volume-link").on("click", function (e) {
      e.preventDefault();

      // Get the volume details from the clicked link
      var volumeDetails = $(this).data("volume");

      // Update the volume details on the right side
      $("#lblVolume").text(volumeDetails);

      // Optionally, you can load specific details for the selected volume
      // Here we use dummy content, but you can fetch real data via AJAX
      $("#volume-details").html(`
            <p>Title: Gradient Descent method for recognizing noisy facial images</p>
            <p>Authors: JaiOm Singh Malik, Rainu Nandal</p>
            <div class="newscss">
                <img src="{% static 'images/pdf_icon.png' %}" style="border-width:0px;">
                &nbsp;<a href="#">Download PDF</a>
                &nbsp;&nbsp;
                <a href="#">Thumbnails</a>
            </div>
        `);
    });
  });
});
