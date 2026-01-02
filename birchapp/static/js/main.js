(function ($) {
  "use strict";

  // Spinner
  var spinner = function () {
    setTimeout(function () {
      if ($("#spinner").length > 0) {
        $("#spinner").removeClass("show");
      }
    }, 1);
  };
  spinner();

  // Initiate the wowjs
  new WOW().init();

  // Sticky Navbar
  $(window).scroll(function () {
    if ($(this).scrollTop() > 300) {
      $(".sticky-top").addClass("shadow-sm").css("top", "0px");
    } else {
      $(".sticky-top").removeClass("shadow-sm").css("top", "-100px");
    }
  });

  // Back to top button
  $(window).scroll(function () {
    if ($(this).scrollTop() > 300) {
      $(".back-to-top").fadeIn("slow");
    } else {
      $(".back-to-top").fadeOut("slow");
    }
  });
  $(".back-to-top").click(function () {
    $("html, body").animate({ scrollTop: 0 }, 1500, "easeInOutExpo");
    return false;
  });

  // Testimonials carousel
  $(".testimonial-carousel").owlCarousel({
    autoplay: true,
    smartSpeed: 1000,
    items: 1,
    dots: true,
    loop: true,
  });
})(jQuery);
document.addEventListener("DOMContentLoaded", function () {
  const sidebarLinks = document.querySelectorAll(".sidebar-navigation-link");
  const navLinks = document.querySelectorAll(".navbar-nav .nav-link");

  // Add 'is-selected' class for sidebar links
  sidebarLinks.forEach((link) => {
    link.addEventListener("click", function () {
      // Remove 'is-selected' class from all links
      sidebarLinks.forEach((l) => l.classList.remove("is-selected"));

      // Add 'is-selected' class to the clicked link
      this.classList.add("is-selected");
    });
  });

  // Add 'active' class for navbar links
  navLinks.forEach((link) => {
    link.addEventListener("click", function () {
      // Remove 'active' class from all navbar links
      navLinks.forEach((l) => l.classList.remove("active"));

      // Add 'active' class to the clicked link
      this.classList.add("active");
    });
  });
});

$(document).ready(function () {
  // Hide all category info sections except the selected one by default
  $(".c-apc__chart-info").hide();
  $(".c-apc__chart-info--a").show(); // Show category A by default

  // Handle category clicks
  $(".c-apc__chart-category").click(function () {
    // Remove the 'selected' class from all categories
    $(".c-apc__chart-category").removeClass("selected");

    // Add the 'selected' class to the clicked category
    $(this).addClass("selected");

    // Get the category data attribute (a, b, c)
    var category = $(this).data("cat");

    // Hide all chart info sections
    $(".c-apc__chart-info").hide();

    // Show the corresponding chart info section
    $(".c-apc__chart-info--" + category).show();
  });
});

var swiper = new Swiper(".swiper-container", {
  loop: true, // Enable looping
  pagination: {
    el: ".swiper-pagination",
    clickable: true,
  },
  navigation: {
    nextEl: ".swiper-button-next",
    prevEl: ".swiper-button-prev",
  },
  autoplay: {
    delay: 5000, // Set autoplay delay (5 seconds)
    disableOnInteraction: false, // Continue autoplay after interaction
  },
});
