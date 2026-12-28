(function () {
  var languages = navigator.languages && navigator.languages.length
    ? navigator.languages
    : [navigator.language || "sv"];
  var primaryLanguage = String(languages[0] || "sv").toLowerCase();
  var locale = primaryLanguage.split(/[-_]/)[0] === "sv" ? "sv" : "en";
  window.chaosLabsLocale = locale;

  var script = document.currentScript;
  var path = script ? script.getAttribute("data-locale-path") : null;
  if (path !== null) {
    window.location.replace("/" + locale + path + window.location.search + window.location.hash);
    return;
  }

  document.documentElement.lang = locale;

  function applyLocale() {
    document.querySelectorAll("[data-sv][data-en]").forEach(function (element) {
      element.textContent = element.getAttribute("data-" + locale);
    });
    document.querySelectorAll("[data-aria-sv][data-aria-en]").forEach(function (element) {
      element.setAttribute("aria-label", element.getAttribute("data-aria-" + locale));
    });
    document.querySelectorAll("[data-title-sv][data-title-en]").forEach(function (element) {
      element.setAttribute("title", element.getAttribute("data-title-" + locale));
    });
    document.querySelectorAll("[data-href-sv][data-href-en]").forEach(function (element) {
      element.setAttribute("href", element.getAttribute("data-href-" + locale));
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyLocale);
  } else {
    applyLocale();
  }
}());
