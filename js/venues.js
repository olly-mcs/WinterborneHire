// Venue pages: the gallery opens each photo full screen, with arrows, swipe and Escape
(function () {
  var buttons = Array.prototype.slice.call(document.querySelectorAll(".vn-gal-open"));
  if (!buttons.length) return;
  var box = document.createElement("dialog");
  box.className = "vn-look";
  box.setAttribute("aria-label", "Photo");
  box.innerHTML =
    '<button type="button" class="vn-look-close" aria-label="Close">&times;</button>' +
    '<button type="button" class="vn-look-prev" aria-label="Previous photo">&#8249;</button>' +
    '<figure class="vn-look-fig"><img alt=""><figcaption><span class="vn-look-text"></span> <a class="vn-look-link">See more</a></figcaption></figure>' +
    '<button type="button" class="vn-look-next" aria-label="Next photo">&#8250;</button>';
  document.body.appendChild(box);
  var img = box.querySelector("img"), text = box.querySelector(".vn-look-text"), link = box.querySelector(".vn-look-link");
  var at = 0;

  function show(i) {
    at = (i + buttons.length) % buttons.length;
    var b = buttons[at], thumb = b.querySelector("img");
    img.src = b.getAttribute("data-full");
    img.alt = thumb ? thumb.alt : "";
    text.textContent = img.alt;
    var href = b.getAttribute("data-link");
    link.hidden = !href;
    if (href) {
      link.href = href;
      link.textContent = href.indexOf("/our-testimonials") === 0 ? "Read their story" : "See these florals";
    }
  }
  buttons.forEach(function (b, i) {
    b.addEventListener("click", function () {
      show(i);
      if (box.showModal) box.showModal(); else box.setAttribute("open", "");
    });
  });
  box.querySelector(".vn-look-close").addEventListener("click", function () { box.close(); });
  box.querySelector(".vn-look-prev").addEventListener("click", function () { show(at - 1); });
  box.querySelector(".vn-look-next").addEventListener("click", function () { show(at + 1); });
  box.addEventListener("click", function (ev) { if (ev.target === box) box.close(); });
  box.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowLeft") show(at - 1);
    if (ev.key === "ArrowRight") show(at + 1);
  });
  var x0 = null;
  box.addEventListener("touchstart", function (ev) { x0 = ev.touches[0].clientX; }, { passive: true });
  box.addEventListener("touchend", function (ev) {
    if (x0 === null) return;
    var dx = ev.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) show(at + (dx < 0 ? 1 : -1));
    x0 = null;
  });
})();
