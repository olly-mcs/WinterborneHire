// Wedding venue pages: the Google map loads only when asked for, since Google Maps sets its own cookies
document.querySelectorAll(".vn-mapbox").forEach(function (box) {
  var button = box.querySelector(".vn-map-load");
  if (!button) return;
  button.addEventListener("click", function () {
    var frame = document.createElement("iframe");
    frame.src = box.getAttribute("data-map-src");
    frame.title = box.getAttribute("data-map-title");
    frame.loading = "lazy";
    frame.referrerPolicy = "no-referrer-when-downgrade";
    box.innerHTML = "";
    box.classList.add("is-loaded");
    box.appendChild(frame);
  });
});
