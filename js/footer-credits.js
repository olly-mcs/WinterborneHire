// Footer: "Site Photography Credits (i)" opens the photographers' credits in a small dialog (scripts/footer_credits.py)
(function () {
  var open = document.querySelector(".footer-credits-open");
  var dialog = document.getElementById("credits-dialog");
  if (!open || !dialog || typeof dialog.showModal !== "function") return;
  open.addEventListener("click", function () { dialog.showModal(); });
  dialog.addEventListener("click", function (e) {
    // the close button, or a click on the dimmed backdrop outside the box
    if (e.target === dialog || e.target.closest("[data-credits-close]")) dialog.close();
  });
  dialog.addEventListener("close", function () { open.focus(); });
})();
