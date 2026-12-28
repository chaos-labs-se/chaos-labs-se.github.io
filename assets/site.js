(function () {
  var root = document.documentElement;
  var storageKey = "chaos-labs-theme";
  var themeColor = document.querySelector('meta[name="theme-color"]');
  var swedish = root.lang === "sv";

  function savedTheme() {
    try {
      var value = localStorage.getItem(storageKey);
      return value === "dark" || value === "light" ? value : "light";
    } catch (error) {
      return "light";
    }
  }

  function applyTheme(theme) {
    var isDark = theme === "dark";
    var actionLabel = isDark
      ? (swedish ? "Byt till ljust läge" : "Switch to light mode")
      : (swedish ? "Byt till mörkt läge" : "Switch to dark mode");
    root.dataset.theme = isDark ? "dark" : "light";
    if (themeColor) {
      themeColor.setAttribute("content", isDark ? "#121212" : "#f4f4f4");
    }
    document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
      button.setAttribute("aria-label", actionLabel);
      button.title = actionLabel;
    });
  }

  applyTheme(savedTheme());

  function initializeToggle() {
    document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
      button.addEventListener("click", function () {
        var theme = root.dataset.theme === "dark" ? "light" : "dark";
        try {
          localStorage.setItem(storageKey, theme);
        } catch (error) {}
        applyTheme(theme);
      });
    });
    applyTheme(root.dataset.theme === "dark" ? "dark" : "light");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeToggle);
  } else {
    initializeToggle();
  }
}());
