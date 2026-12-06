// protótipo do vidro: aplica as escolhas guardadas antes de a página aparecer
(function () {
  var r = document.documentElement;
  var pega = function (k, d) { try { var v = window.localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } };
  r.classList.toggle("vd-on", pega("dp666.proto.vidro", "on") === "on");
  r.classList.toggle("vd-fume", pega("dp666.proto.tom", "tema") === "fume");
  r.classList.toggle("vd-sem", pega("dp666.vidro", "") === "reduzir");
})();
