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

// Venues map on phones: it scrolls sideways, so start on the middle of Dorset, show arrows at each side and a
// "swipe" hint until the map is first moved
(function () {
  var frame = document.querySelector(".vn-map-frame");
  if (!frame) return;
  var box = frame.querySelector(".vn-map-scroll");
  var prev = frame.querySelector(".vn-map-prev"), next = frame.querySelector(".vn-map-next");
  var started = false;

  function update() {
    var max = box.scrollWidth - box.clientWidth;
    prev.disabled = box.scrollLeft < 4;
    next.disabled = box.scrollLeft > max - 4;
  }
  function start() {
    var max = box.scrollWidth - box.clientWidth;
    if (max <= 0) return;
    box.style.scrollBehavior = "auto";
    box.scrollLeft = max * 0.45;
    box.style.scrollBehavior = "";
    update();
  }
  box.addEventListener("scroll", function () {
    if (started) frame.classList.add("is-moved");
    update();
  }, { passive: true });
  prev.addEventListener("click", function () { box.scrollBy({ left: -box.clientWidth * 0.6 }); });
  next.addEventListener("click", function () { box.scrollBy({ left: box.clientWidth * 0.6 }); });
  window.addEventListener("resize", update);
  // the scroll that centres the map isn't the visitor's, so the hint stays until they move it themselves
  start();
  setTimeout(function () { started = true; }, 100);
})();
