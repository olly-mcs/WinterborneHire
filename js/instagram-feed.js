// Instagram feed: loads the latest posts from our Behold feed (behold.so, which keeps the Instagram connection
// and its token up to date) and shows them as a grid linking to each post. The Behold feed ID is in the page's
// data-behold-feed attribute. If the feed can't load, the grid is removed and only the follow link stays.
(function () {
  var grid = document.querySelector("[data-instagram-feed]");
  if (!grid) return;
  var count = parseInt(grid.getAttribute("data-count"), 10) || 8;
  var feed = grid.getAttribute("data-behold-feed");
  if (!feed) { grid.remove(); return; }

  function altText(caption) {
    var text = (caption || "").replace(/\s+/g, " ").trim();
    var firstSentence = text.split(/(?<=[.!?])\s/)[0];
    return firstSentence ? firstSentence.slice(0, 120) : "Instagram post by Winterborne Hire & Styling";
  }

  // Behold's square copies of the photo (stable links); Instagram's own links expire after a few days
  function imageOf(post) {
    var s = post.sizes || {};
    return (s.medium && s.medium.mediaUrl) || (s.large && s.large.mediaUrl) || post.thumbnailUrl || post.mediaUrl;
  }

  function render(posts) {
    var fragment = document.createDocumentFragment();
    posts.filter(function (p) { return p.visibility !== "hidden" && p.permalink && imageOf(p); })
      .slice(0, count).forEach(function (post) {
        var caption = post.prunedCaption || post.caption || "";
        var link = document.createElement("a");
        link.className = "instagram-feed-item";
        link.href = post.permalink;
        link.target = "_blank";
        link.rel = "noopener";
        if (post.mediaType === "VIDEO") link.classList.add("is-video");
        if (post.mediaType === "CAROUSEL_ALBUM") link.classList.add("is-carousel");

        var img = document.createElement("img");
        img.src = imageOf(post);
        img.alt = altText(caption);
        img.width = 700;
        img.height = 700;
        img.loading = "lazy";
        img.decoding = "async";
        img.addEventListener("error", function () { link.remove(); });
        link.appendChild(img);

        if (caption) {
          var cap = document.createElement("span");
          cap.className = "instagram-feed-caption";
          cap.setAttribute("aria-hidden", "true");
          cap.textContent = caption.length > 140 ? caption.slice(0, 140).trim() + "…" : caption;
          link.appendChild(cap);
        }
        fragment.appendChild(link);
      });
    if (!fragment.childNodes.length) { grid.remove(); return; }
    grid.innerHTML = "";
    grid.appendChild(fragment);
    grid.classList.remove("is-loading");
    // 6 posts (or 3, 9) sit 3 across so the rows stay full; 8 sit 4 across
    var n = grid.children.length;
    if (n % 4 !== 0 && n % 3 === 0) grid.classList.add("is-three-across");
  }

  fetch("https://feeds.behold.so/" + encodeURIComponent(feed))
    .then(function (res) { if (!res.ok) throw new Error(res.status); return res.json(); })
    .then(function (data) {
      var posts = Array.isArray(data) ? data : data && data.posts;
      if (posts && posts.length) render(posts);
      else grid.remove();
    })
    .catch(function () { grid.remove(); });
})();
