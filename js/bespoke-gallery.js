// Bespoke Florals product pages: the photo slider. The photos sit in a scroll-snapping strip, so swiping works on
// phones; the arrows, thumbnails and arrow keys move it, and the counter and thumbnails follow it.
(function () {
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-gallery]").forEach(function (gallery) {
    var track = gallery.querySelector(".pd-track");
    var total = track.children.length;
    var thumbs = gallery.querySelectorAll(".pd-thumb");
    var count = gallery.querySelector("[data-count]");
    var current = 0;

    function go(i) {
      i = (i + total) % total;
      track.scrollTo({ left: i * track.clientWidth, behavior: reduceMotion ? "auto" : "smooth" });
    }

    // full-size photos for the slide in view and its neighbours (the rest start as small copies, see the build script)
    function sharpen(i) {
      [i - 1, i, i + 1].forEach(function (j) {
        var slide = track.children[(j + total) % total];
        var photo = slide && slide.querySelector("img[data-srcset]");
        if (!photo) return;
        photo.sizes = photo.getAttribute("data-sizes");
        photo.srcset = photo.getAttribute("data-srcset");
        photo.removeAttribute("data-srcset");
      });
    }

    function mark(i) {
      current = i;
      sharpen(i);
      count.textContent = i + 1;
      thumbs.forEach(function (thumb, j) {
        thumb.classList.toggle("is-active", j === i);
        if (j === i) thumb.setAttribute("aria-current", "true");
        else thumb.removeAttribute("aria-current");
      });
      // keep the current thumbnail in view when the row scrolls (without moving the page)
      var row = thumbs.length && thumbs[0].closest(".pd-thumbs");
      var item = thumbs[i] && thumbs[i].parentNode;
      if (row && item) {
        if (item.offsetLeft < row.scrollLeft) row.scrollLeft = item.offsetLeft;
        else if (item.offsetLeft + item.offsetWidth > row.scrollLeft + row.clientWidth) {
          row.scrollLeft = item.offsetLeft + item.offsetWidth - row.clientWidth;
        }
      }
    }

    // as soon as the visitor reaches for the slider, get the next photo ready
    ["pointerenter", "touchstart", "focusin"].forEach(function (type) {
      gallery.addEventListener(type, function () { sharpen(current); }, { once: true, passive: true });
    });

    track.addEventListener("scroll", function () {
      var i = Math.round(track.scrollLeft / track.clientWidth);
      if (i !== current && i >= 0 && i < total) mark(i);
    }, { passive: true });

    gallery.querySelector("[data-prev]").addEventListener("click", function () { go(current - 1); });
    gallery.querySelector("[data-next]").addEventListener("click", function () { go(current + 1); });
    thumbs.forEach(function (thumb) {
      thumb.addEventListener("click", function () { go(Number(thumb.getAttribute("data-slide"))); });
    });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); go(current - 1); }
      if (e.key === "ArrowRight") { e.preventDefault(); go(current + 1); }
    });
  });
})();
