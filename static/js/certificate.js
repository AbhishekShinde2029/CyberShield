(function () {
  "use strict";
  const printBtn = document.getElementById("print-cert-btn");
  if (printBtn) {
    printBtn.addEventListener("click", () => window.print());
  }
})();
