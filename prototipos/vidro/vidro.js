// PROTÓTIPO · Liquid Glass e detalhes do iOS 26: o painel da prévia, o botão "Reduzir transparência" no menu, a luz do
// toque, o botão Menu que volta ao subir a página e a lente (só nos navegadores Chromium)
(function () {
  var r = document.documentElement, en = /^en/.test(r.lang);
  var T = en ? {
    chip: "Prototype: glass", titulo: "Liquid Glass prototype", vidro: "Glass", on: "On", off: "Off", tom: "Tone",
    tema: "Theme", fume: "Smoked", reduzir: "Reduce transparency",
    lente: "Lens: active in this browser (Chrome or Edge).",
    semLente: "Lens: Chrome and Edge only. Safari shows frosted glass, without the edge bending.",
    nota: "Glass only on the floating controls: Menu, section card, minimized radio and reading bar."
  } : {
    chip: "Protótipo: vidro", titulo: "Protótipo do Liquid Glass", vidro: "Vidro", on: "Ligado", off: "Desligado", tom: "Tom",
    tema: "Do tema", fume: "Fumê", reduzir: "Reduzir transparência",
    lente: "Lente: ativa neste navegador (Chrome ou Edge).",
    semLente: "Lente: só no Chrome e no Edge. No Safari, fica o vidro fosco, sem a curva nas bordas.",
    nota: "Vidro só nos controles que flutuam: Menu, cartão da seção, rádio minimizado e barra de leitura."
  };
  var pega = function (k, d) { try { var v = window.localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } };
  var guarda = function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* sem armazenamento */ } };
  var el = function (tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs) if (Object.prototype.hasOwnProperty.call(attrs, k)) e.setAttribute(k, attrs[k]);
    if (html) e.innerHTML = html;
    return e;
  };

  // a lente: só onde o backdrop-filter aceita filtro SVG (Chromium). O filtro já está no começo do <body>
  var marcas = navigator.userAgentData && navigator.userAgentData.brands;
  var chromium = !!(marcas && marcas.some(function (x) { return /Chromium/.test(x.brand); }));
  if (chromium && document.getElementById("vd-lente")) r.classList.add("vd-lente");

  function pintar() {
    r.classList.toggle("vd-on", pega("dp666.proto.vidro", "on") === "on");
    r.classList.toggle("vd-fume", pega("dp666.proto.tom", "tema") === "fume");
    r.classList.toggle("vd-sem", pega("dp666.vidro", "") === "reduzir");
    document.querySelectorAll("[data-vd-vidro]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-vd-vidro") === pega("dp666.proto.vidro", "on"))); });
    document.querySelectorAll("[data-vd-tom]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-vd-tom") === pega("dp666.proto.tom", "tema"))); });
    document.querySelectorAll(".vd-reduzir").forEach(function (b) { b.setAttribute("aria-pressed", String(pega("dp666.vidro", "") === "reduzir")); });
  }

  // a borda de rolagem, embaixo, onde ficam o botão Menu e o rádio minimizado (só no guia interativo)
  var knob = document.getElementById("sintonia");
  if (knob) document.body.appendChild(el("div", { "class": "vd-borda", "aria-hidden": "true" }));

  // o painel do protótipo
  var proto = el("div", { "class": "vd-proto" });
  var chip = el("button", { "class": "vd-chip", type: "button", "aria-expanded": "false", "aria-controls": "vd-painel" }, '<i aria-hidden="true"></i>' + T.chip);
  var painel = el("div", { "class": "vd-painel", id: "vd-painel", role: "group", "aria-label": T.titulo, hidden: "" },
    '<p class="vd-tit">' + T.titulo + "</p>" +
    '<div class="vd-linha"><span id="vd-l1">' + T.vidro + '</span><div class="vd-seg" role="group" aria-labelledby="vd-l1">' +
    '<button type="button" data-vd-vidro="on">' + T.on + '</button><button type="button" data-vd-vidro="off">' + T.off + "</button></div></div>" +
    '<div class="vd-linha"><span id="vd-l2">' + T.tom + '</span><div class="vd-seg" role="group" aria-labelledby="vd-l2">' +
    '<button type="button" data-vd-tom="tema">' + T.tema + '</button><button type="button" data-vd-tom="fume">' + T.fume + "</button></div></div>" +
    (knob ? "" : '<div class="vd-linha"><button type="button" class="vd-reduzir" aria-pressed="false">' + T.reduzir + "</button></div>") +
    '<p class="vd-nota">' + (r.classList.contains("vd-lente") ? T.lente : T.semLente) + "</p>" +
    '<p class="vd-nota">' + T.nota + "</p>");
  proto.appendChild(chip);
  proto.appendChild(painel);
  document.body.appendChild(proto);
  chip.addEventListener("click", function () {
    var abrir = painel.hidden;
    painel.hidden = !abrir;
    chip.setAttribute("aria-expanded", String(abrir));
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !painel.hidden) { painel.hidden = true; chip.setAttribute("aria-expanded", "false"); chip.focus(); } });
  painel.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b) return;
    if (b.hasAttribute("data-vd-vidro")) guarda("dp666.proto.vidro", b.getAttribute("data-vd-vidro"));
    if (b.hasAttribute("data-vd-tom")) guarda("dp666.proto.tom", b.getAttribute("data-vd-tom"));
    pintar();
  });

  // "Reduzir transparência" no rodapé do menu, ao lado do tema: o Safari não informa essa escolha do aparelho ao site
  var conta = document.querySelector(".pausa-conta");
  if (conta) {
    var red = el("button", { "class": "vd-reduzir", type: "button", "aria-pressed": "false" },
      '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="4"></rect><path d="M4 14 L14 4 M9 20 L20 9"></path></svg><span>' + T.reduzir + "</span>");
    var temaBtn = conta.querySelector(".tema-btn");
    if (temaBtn && temaBtn.nextSibling) conta.insertBefore(red, temaBtn.nextSibling); else conta.appendChild(red);
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".vd-reduzir");
    if (!b) return;
    guarda("dp666.vidro", pega("dp666.vidro", "") === "reduzir" ? "" : "reduzir");
    pintar();
  });

  // a luz do toque: nasce onde o dedo (ou o ponteiro) encosta e se apaga devagar
  var vidros = ".sintonia, .rv-mini, .vd-chip";
  document.addEventListener("pointerdown", function (e) {
    var v = e.target.closest(vidros);
    if (!v || !r.classList.contains("vd-on")) return;
    var q = v.getBoundingClientRect();
    v.style.setProperty("--vd-x", (e.clientX - q.left) + "px");
    v.style.setProperty("--vd-y", (e.clientY - q.top) + "px");
    v.classList.add("vd-toque");
  }, { passive: true });
  var soltar = function () { document.querySelectorAll(".vd-toque").forEach(function (v) { v.classList.remove("vd-toque"); }); };
  ["pointerup", "pointercancel", "pointerleave", "scroll"].forEach(function (t) { window.addEventListener(t, soltar, { passive: true }); });

  // o botão Menu encolhe ao descer a página (o guia já faz) e volta inteiro ao subir, como a barra de abas do iOS 26
  if (knob) {
    var ultimo = window.scrollY, conta2 = 0;
    window.addEventListener("scroll", function () {
      var y = window.scrollY, d = y - ultimo;
      ultimo = y;
      conta2 = (d > 0) === (conta2 > 0) ? conta2 + d : d;
      if (conta2 < -24) knob.classList.add("vd-solta");
      else if (conta2 > 12 || y <= 48) knob.classList.remove("vd-solta");
    }, { passive: true });
  }

  pintar();
})();
