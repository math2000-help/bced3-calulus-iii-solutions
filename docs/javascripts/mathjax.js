// Keep these macros in step with latex/macros.tex
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true,
    macros: {
      R: "\\mathbb{R}",
      vb: ["\\mathbf{#1}", 1],
      ang: ["\\left\\langle #1 \\right\\rangle", 1],
      norm: ["\\left\\lvert #1 \\right\\rvert", 1],
      dd: "\\,\\mathrm{d}",
      pd: ["\\frac{\\partial #1}{\\partial #2}", 2]
    }
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex"
  }
};

document$.subscribe(() => {
  MathJax.startup.output.clearCache();
  MathJax.typesetClear();
  MathJax.texReset();
  MathJax.typesetPromise();
});
