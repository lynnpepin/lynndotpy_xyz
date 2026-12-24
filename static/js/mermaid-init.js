// Draws ```mermaid code blocks as diagrams, using the vendored static/mermaid/.
// Loaded only on pages with `[extra] mermaid = true` (partials/mermaid.html).
// Colours come from the scheme's CSS variables, and diagrams are redrawn when the
// theme changes. Without JS, or if a diagram has an error, the code block stays.
(function () {
  if (!window.mermaid) return;

  var diagrams = [];
  document.querySelectorAll('pre > code[data-lang="mermaid"]').forEach(function (code) {
    var pre = code.parentElement;
    // copy-code.js runs first and may have wrapped the <pre>.
    diagrams.push({ source: code.textContent, block: pre.closest(".code-block") || pre, box: null });
  });
  if (!diagrams.length) return;

  // Mermaid can't parse var() or color-mix(), so turn each variable into plain hex,
  // painted over the page background to flatten any alpha.
  var canvas = document.createElement("canvas");
  canvas.width = canvas.height = 1;
  var ctx = canvas.getContext("2d", { willReadFrequently: true });
  function colour(name) {
    var probe = document.createElement("span");
    document.body.appendChild(probe);
    ["--background", name].forEach(function (v) {
      probe.style.color = "var(" + v + ")";
      ctx.fillStyle = getComputedStyle(probe).color;
      ctx.fillRect(0, 0, 1, 1);
    });
    probe.remove();
    var px = ctx.getImageData(0, 0, 1, 1).data;
    return "#" + [px[0], px[1], px[2]].map(function (n) {
      return n.toString(16).padStart(2, "0");
    }).join("");
  }

  function isDark() {
    var t = document.documentElement.dataset.theme;
    return t ? t === "dark" : systemDark.matches;
  }

  var run = 0;
  async function draw() {
    var id = ++run;
    var font = getComputedStyle(document.body).fontFamily;
    // Labels are measured while drawing, so the webfont has to be ready.
    try { await document.fonts.load("16px " + font); } catch (e) {}
    if (id !== run) return;

    var text = colour("--color");
    var line = colour("--color-soft");
    mermaid.initialize({
      startOnLoad: false,
      securityLevel: "strict",
      theme: "base",
      fontFamily: font,
      themeVariables: {
        darkMode: isDark(),
        fontFamily: font,
        fontSize: "16px",
        background: colour("--background"),
        primaryColor: colour("--surface"),
        primaryTextColor: text,
        primaryBorderColor: colour("--link"),
        secondaryColor: colour("--surface-2"),
        tertiaryColor: colour("--surface-2"),
        textColor: text,
        lineColor: line,
        edgeLabelBackground: colour("--background")
      }
    });

    for (var i = 0; i < diagrams.length; i++) {
      var d = diagrams[i];
      try {
        var out = await mermaid.render("mermaid-" + run + "-" + i, d.source);
        if (id !== run) return;
        if (!d.box) {
          d.box = document.createElement("div");
          d.box.className = "mermaid-diagram";
          d.block.replaceWith(d.box);
        }
        d.box.innerHTML = out.svg;
      } catch (e) {
        console.error("Mermaid diagram " + (i + 1) + ":", e);
      }
    }
  }

  var systemDark = window.matchMedia("(prefers-color-scheme: dark)");
  systemDark.addEventListener("change", draw);
  new MutationObserver(draw).observe(document.documentElement, { attributeFilter: ["data-theme"] });
  draw();
})();
