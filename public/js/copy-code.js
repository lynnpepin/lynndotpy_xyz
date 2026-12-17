// Adds a small "copy" button to each code block. The button sits on a
// wrapper around the <pre>, so it stays in the corner while the code scrolls.
// Without the Clipboard API (e.g. plain http) no buttons are added.
(function () {
  if (!navigator.clipboard) return;

  document.querySelectorAll("pre > code").forEach(function (code) {
    var pre = code.parentElement;
    var wrap = document.createElement("div");
    wrap.className = "code-block";
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);

    var button = document.createElement("button");
    button.type = "button";
    button.className = "copy-button";
    button.textContent = "copy";
    button.setAttribute("aria-label", "Copy code to clipboard");
    wrap.appendChild(button);

    var timer;
    button.addEventListener("click", function () {
      navigator.clipboard.writeText(code.textContent.replace(/\n$/, "")).then(
        function () { flash("copied"); },
        function () { flash("failed"); }
      );
    });

    function flash(label) {
      button.textContent = label;
      clearTimeout(timer);
      timer = setTimeout(function () { button.textContent = "copy"; }, 1500);
    }
  });
})();
