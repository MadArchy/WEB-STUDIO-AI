(function () {
  document.documentElement.classList.add("etapas-depth");
  if (!document.querySelector(".etapas-grain")) {
    var grain = document.createElement("div");
    grain.className = "etapas-grain";
    grain.setAttribute("aria-hidden", "true");
    var vignette = document.createElement("div");
    vignette.className = "etapas-vignette";
    vignette.setAttribute("aria-hidden", "true");
    document.body.appendChild(grain);
    document.body.appendChild(vignette);
  }
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var videos = Array.prototype.slice.call(document.querySelectorAll("video"));
  if (!videos.length) return;
  var tx = 0;
  var ty = 0;
  var cx = 0;
  var cy = 0;
  window.addEventListener("pointermove", function (event) {
    tx = (event.clientX / window.innerWidth - 0.5) * 16;
    ty = (event.clientY / window.innerHeight - 0.5) * 10;
  }, { passive: true });
  function frame() {
    cx += (tx - cx) * 0.06;
    cy += (ty - cy) * 0.06;
    for (var i = 0; i < videos.length; i++) {
      videos[i].style.transform = "scale(1.06) translate3d(" + (-cx).toFixed(2) + "px," + (-cy).toFixed(2) + "px,0)";
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
