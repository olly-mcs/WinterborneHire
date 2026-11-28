// Homepage hero: click or drag the folded corner to peel the photo back and show the map of venues we've styled.
// The map comes from /wedding-venues the first time the corner is touched, so the homepage stays light.
(function () {
  var peel = document.querySelector("[data-peel]");
  if (!peel) return;
  var hero = peel.parentElement;
  var flap = peel.querySelector(".peel-flap");
  var mapBox = peel.querySelector(".peel-map");
  var closeBtn = peel.querySelector(".peel-close");
  var loaded = false, open = false;
  var small = window.matchMedia("(max-width: 767px)");

  function load() {
    if (loaded) return;
    loaded = true;
    var css = document.createElement("link");
    css.rel = "stylesheet";
    css.href = peel.getAttribute("data-css");
    document.head.appendChild(css);
    fetch("/wedding-venues")
      .then(function (r) { return r.text(); })
      .then(function (text) {
        var doc = new DOMParser().parseFromString(text, "text/html");
        var svg = doc.querySelector(".vn-map-scroll svg");
        if (svg) mapBox.appendChild(document.importNode(svg, true));
      })
      .catch(function () { loaded = false; });
  }

  function base() { return small.matches ? 76 : 96; }
  function full() { var r = hero.getBoundingClientRect(); return (r.width + r.height) * 1.05; }
  function setPeel(px) { peel.style.setProperty("--peel", px + "px"); }

  function openMap() {
    load();
    open = true;
    peel.classList.add("is-open");
    flap.setAttribute("aria-expanded", "true");
    setPeel(full());
    if (small.matches) {
      // phones: the map is too small inside the hero, so go to the venues page once the corner has turned
      setTimeout(function () { location.href = "/wedding-venues"; }, 650);
      return;
    }
    closeBtn.focus({ preventScroll: true });
  }

  function closeMap() {
    open = false;
    peel.classList.remove("is-open");
    flap.setAttribute("aria-expanded", "false");
    peel.style.removeProperty("--peel");
    flap.focus({ preventScroll: true });
  }

  // drag the corner: the fold follows the pointer; let go past a third of the way and it opens, else it springs back
  var start = null, moved = false;
  flap.addEventListener("pointerenter", load);
  flap.addEventListener("focus", load);
  flap.addEventListener("pointerdown", function (ev) {
    if (open) return;
    load();
    start = { x: ev.clientX, y: ev.clientY };
    moved = false;
    flap.setPointerCapture(ev.pointerId);
  });
  flap.addEventListener("pointermove", function (ev) {
    if (!start) return;
    if (Math.abs(ev.clientX - start.x) + Math.abs(ev.clientY - start.y) > 6) moved = true;
    if (!moved) return;
    peel.classList.add("is-dragging");
    var r = hero.getBoundingClientRect();
    setPeel(Math.max(base(), Math.min(full(), (r.right - ev.clientX) + (ev.clientY - r.top))));
  });
  function release(ev) {
    if (!start) return;
    start = null;
    peel.classList.remove("is-dragging");
    var r = hero.getBoundingClientRect();
    var reach = (r.right - ev.clientX) + (ev.clientY - r.top);
    if (!moved || reach > Math.min(r.width, r.height) * 0.33) openMap();
    else peel.style.removeProperty("--peel");
  }
  flap.addEventListener("pointerup", release);
  flap.addEventListener("pointercancel", function () {
    start = null;
    peel.classList.remove("is-dragging");
    peel.style.removeProperty("--peel");
  });
  flap.addEventListener("keydown", function (ev) {
    if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); openMap(); }
  });
  closeBtn.addEventListener("click", closeMap);
  document.addEventListener("keydown", function (ev) {
    if (open && ev.key === "Escape") closeMap();
  });
})();
