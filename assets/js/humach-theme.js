(function () {
  "use strict";

  var theme = "light";
  try {
    var saved = window.localStorage.getItem("humach-theme");
    if (saved === "dark" || saved === "light") theme = saved;
  } catch (error) {
    // Storage can be unavailable in private browsing; the default theme remains usable.
  }
  document.documentElement.setAttribute("data-theme", theme);

  function syncControls() {
    document.querySelectorAll(".theme-toggle").forEach(function (button) {
      var dark = document.documentElement.getAttribute("data-theme") === "dark";
      button.setAttribute("aria-pressed", String(dark));
      button.setAttribute("aria-label", "Switch to " + (dark ? "light" : "dark") + " theme");
      var label = button.querySelector("span");
      var icon = button.querySelector("i");
      if (label) label.textContent = dark ? "Light mode" : "Dark mode";
      if (icon) icon.className = dark ? "bi bi-sun" : "bi bi-moon-stars";
    });
  }

  document.addEventListener("click", function (event) {
    if (!event.target.closest(".theme-toggle")) return;
    var next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    try { window.localStorage.setItem("humach-theme", next); } catch (error) { /* Keep the in-page theme usable without storage. */ }
    syncControls();
  });
  document.addEventListener("DOMContentLoaded", syncControls);
  if (document.readyState !== "loading") syncControls();
})();
