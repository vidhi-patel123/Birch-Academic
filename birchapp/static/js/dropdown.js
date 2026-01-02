document.addEventListener("DOMContentLoaded", function () {
  // Load countries
  fetch("static/json/countries.json")
    .then((response) => response.json())
    .then((data) => {
      const countryDropdown = document.getElementById("country");
      data.forEach((country) => {
        const option = document.createElement("option");
        option.value = country.code;
        option.textContent = country.name;
        countryDropdown.appendChild(option);
      });
    })
    .catch((error) => console.error("Error loading countries:", error));

  // Load states when country changes
  document.getElementById("country").addEventListener("change", function () {
    const selectedCountry = this.value;
    const stateDropdown = document.getElementById("state");
    const cityDropdown = document.getElementById("city");

    // Clear existing options
    stateDropdown.innerHTML = '<option value="">Select State</option>';
    cityDropdown.innerHTML =
      '<option value="">Select City/Town</option><option value="other">Other City/Town</option>';

    if (selectedCountry) {
      fetch("static/json/state.json")
        .then((response) => response.json())
        .then((data) => {
          const states = data[selectedCountry];
          if (states) {
            states.forEach((state) => {
              const option = document.createElement("option");
              option.value = state.code;
              option.textContent = state.name;
              stateDropdown.appendChild(option);
            });

            // Add the "Other State" option
            const otherOption = document.createElement("option");
            otherOption.value = "other";
            otherOption.textContent = "Other State";
            stateDropdown.appendChild(otherOption);
          }
        })
        .catch((error) => console.error("Error loading states:", error));
    }
  });

  // Load cities when state changes
  document.getElementById("state").addEventListener("change", function () {
    const selectedState = this.value;
    const cityDropdown = document.getElementById("city");

    // Clear existing options
    cityDropdown.innerHTML =
      '<option value="">Select City/Town</option><option value="other">Other City/Town</option>';

    if (selectedState && selectedState !== "other") {
      fetch("static/json/city.json")
        .then((response) => response.json())
        .then((data) => {
          const cities = data[selectedState];
          if (cities) {
            cities.forEach((city) => {
              const option = document.createElement("option");
              option.value = city.code;
              option.textContent = city.name;
              cityDropdown.appendChild(option);
            });

            // Add the "Other City/Town" option
            const otherOption = document.createElement("option");
            otherOption.value = "other";
            otherOption.textContent = "Other City/Town";
            cityDropdown.appendChild(otherOption);
          }
        })
        .catch((error) => console.error("Error loading cities:", error));
    }
  });

  // Handle the "Other State" functionality
  const stateDropdown = document.getElementById("state");
  const newStateField = document.getElementById("newStateField");
  const newStateInput = document.getElementById("newStateInput");
  const resetStateLink = document.getElementById("resetState");

  stateDropdown.addEventListener("change", function () {
    const selectedValue = this.value;

    if (selectedValue === "other") {
      // Hide the dropdown and show the input field
      stateDropdown.style.display = "none";
      newStateField.style.display = "block";
    } else {
      // If any other option is selected, hide the input field and show the dropdown
      newStateField.style.display = "none";
      stateDropdown.style.display = "block";
    }
  });

  // Handle the "Other City/Town" functionality
  const cityDropdown = document.getElementById("city");
  const newCityField = document.getElementById("newCityField");
  const newCityInput = document.getElementById("newCityInput");
  const resetCityLink = document.getElementById("resetCity");

  cityDropdown.addEventListener("change", function () {
    const selectedValue = this.value;

    if (selectedValue === "other") {
      // Hide the dropdown and show the input field
      cityDropdown.style.display = "none";
      newCityField.style.display = "block";
    } else {
      // If any other option is selected, hide the input field and show the dropdown
      newCityField.style.display = "none";
      cityDropdown.style.display = "block";
    }
  });

  // Reset functionality for "Other State"
  resetStateLink.addEventListener("click", function (event) {
    event.preventDefault();
    newStateField.style.display = "none";
    newStateInput.value = ""; // Clear the input field
    stateDropdown.style.display = "block";
    stateDropdown.value = ""; // Reset the dropdown
  });

  // Reset functionality for "Other City/Town"
  resetCityLink.addEventListener("click", function (event) {
    event.preventDefault();
    newCityField.style.display = "none";
    newCityInput.value = ""; // Clear the input field
    cityDropdown.style.display = "block";
    cityDropdown.value = ""; // Reset the dropdown
  });
});
