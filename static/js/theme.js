// Three-state colour theme toggle: System -> Light -> Dark -> System.
// The choice is kept in localStorage under "theme" ("light" or "dark"; no entry
// means System), so nothing is sent to the server. window.applyTheme (inline in
// partials/head.html) does the switching. The button ships hidden and is only
// shown when storage works, so without JS or storage the site follows the system.
(function () {
  var KEY = "theme";
  var button = document.querySelector(".theme-toggle");
  if (!button || !window.applyTheme) return;

  try {
    localStorage.getItem(KEY);
  } catch (e) {
    return;
  }

  var order = ["system", "light", "dark"];
  var names = { system: "System", light: "Light", dark: "Dark" };

  function render(mode) {
    var next = order[(order.indexOf(mode) + 1) % order.length];
    button.dataset.mode = mode;
    button.title = "Theme: " + names[mode];
    button.setAttribute("aria-label", "Theme: " + names[mode] + ". Switch to " + names[next]);
  }

  function current() {
    var t = document.documentElement.dataset.theme;
    return t === "light" || t === "dark" ? t : "system";
  }

  button.addEventListener("click", function () {
    var mode = window.applyTheme(order[(order.indexOf(current()) + 1) % order.length]);
    try {
      if (mode === "system") localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, mode);
    } catch (e) {}
    render(mode);
  });

  // Keep other open tabs in step.
  window.addEventListener("storage", function (e) {
    if (e.key === KEY || e.key === null) render(window.applyTheme(e.newValue));
  });

  render(current());
  button.hidden = false;
})();
