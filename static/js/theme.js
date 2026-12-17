// Three-state colour theme toggle. From System the first press always flips what's on
// screen: System -> Dark -> Light when the system is light, System -> Light -> Dark
// when it's dark, then back to System.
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

  var systemDark = window.matchMedia("(prefers-color-scheme: dark)");
  function order() {
    return systemDark.matches ? ["system", "light", "dark"] : ["system", "dark", "light"];
  }
  var names = { system: "System", light: "Light", dark: "Dark" };

  function render(mode) {
    var o = order();
    var next = o[(o.indexOf(mode) + 1) % o.length];
    button.dataset.mode = mode;
    button.title = "Theme: " + names[mode];
    button.setAttribute("aria-label", "Theme: " + names[mode] + ". Switch to " + names[next]);
  }

  function current() {
    var t = document.documentElement.dataset.theme;
    return t === "light" || t === "dark" ? t : "system";
  }

  button.addEventListener("click", function () {
    var o = order();
    var mode = window.applyTheme(o[(o.indexOf(current()) + 1) % o.length]);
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

  // The "Switch to" label depends on the system setting, so refresh it if that changes.
  systemDark.addEventListener("change", function () { render(current()); });

  render(current());
  button.hidden = false;
})();
