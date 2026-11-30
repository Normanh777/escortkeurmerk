/* Escort Keurmerk banner. Plak op je site:
   <script src="https://escortkeurmerk.nl/assets/banner.js" data-vorm="rond" async></script>
   data-vorm: rond, liggend of liggend-licht. data-breedte: breedte in pixels (optioneel). */
(function () {
  var s = document.currentScript;
  if (!s) return;
  var vormen = { "rond": [160, 160], "liggend": [320, 100], "liggend-licht": [320, 100] };
  var vorm = s.getAttribute("data-vorm");
  if (!vormen[vorm]) vorm = "rond";
  var b = parseInt(s.getAttribute("data-breedte"), 10) || vormen[vorm][0];
  var h = Math.round(b * vormen[vorm][1] / vormen[vorm][0]);
  var a = document.createElement("a");
  a.href = "https://escortkeurmerk.nl/";
  a.title = "Escort Keurmerk";
  a.style.display = "inline-block";
  var i = document.createElement("img");
  i.src = "https://escortkeurmerk.nl/assets/banners/keurmerk-" + vorm + ".svg";
  i.alt = "Escort Keurmerk: escortbureau met vergunning";
  i.width = b; i.height = h; i.loading = "lazy";
  i.style.cssText = "display:block;max-width:100%;height:auto;border:0";
  a.appendChild(i);
  s.parentNode.insertBefore(a, s);
})();
