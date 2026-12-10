// FlashMatik doc — page « À compléter »
// Rend les questions de ../questions.json, réponses persistées en localStorage,
// export copiable (presse-papier + bloc texte) pour renvoyer au mainteneur.
(function () {
  var KEY = "flashmatik-q-";
  var root = document.getElementById("qroot");
  if (!root) return;

  fetch("../questions.json", { cache: "no-store" })
    .then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    })
    .then(function (list) {
      build(list);
    })
    .catch(function (e) {
      root.innerHTML =
        '<p class="warn">Impossible de charger questions.json (' +
        e.message + "). Le fichier doit être servi par le site.</p>";
    });

  function build(list) {
    var bar = document.createElement("div");
    bar.className = "qbar";
    bar.innerHTML =
      '<button class="primary" id="qexport">Exporter mes réponses</button>' +
      '<button id="qclear">Réinitialiser</button>' +
      '<span id="qcount"></span><pre id="qout"></pre>';
    root.parentNode.insertBefore(bar, root);

    list.forEach(function (item, i) {
      var card = document.createElement("div");
      card.className = "qcard";
      card.innerHTML =
        '<div class="cat">' + esc(item.cat) + "</div>" +
        "<label>" + esc(item.q) + "</label>" +
        (item.ctx ? '<p class="ctx">' + esc(item.ctx) + "</p>" : "") +
        '<textarea data-id="' + item.id + '" placeholder="Ta réponse…"></textarea>' +
        '<div class="actions"><span class="saved"></span></div>';
      var ta = card.querySelector("textarea");
      var saved = card.querySelector(".saved");
      var storeKey = KEY + item.id;
      var v = localStorage.getItem(storeKey);
      if (v) ta.value = v;
      ta.addEventListener("input", function () {
        if (ta.value.trim()) localStorage.setItem(storeKey, ta.value);
        else localStorage.removeItem(storeKey);
        saved.textContent = ta.value.trim() ? "✓ enregistrée (local)" : "";
        updateCount();
      });
      if (v) saved.textContent = "✓ enregistrée (local)";
      root.appendChild(card);
    });
    updateCount();

    function updateCount() {
      var n = 0;
      list.forEach(function (item) {
        if (localStorage.getItem(KEY + item.id)) n++;
      });
      document.getElementById("qcount").textContent =
        "Réponses : " + n + " / " + list.length;
    }

    function collect() {
      var out = [], missing = [];
      list.forEach(function (item) {
        var a = (localStorage.getItem(KEY + item.id) || "").trim();
        if (a) out.push("[" + item.cat + "] Q: " + item.q + "\nA: " + a);
        else missing.push(item.q);
      });
      return (
        "# Réponses FlashMatik — " + new Date().toLocaleDateString("fr-FR") +
        "\n\n" + out.join("\n\n") +
        (missing.length
          ? "\n\n---\nNon répondues (" + missing.length + ") :\n- " +
            missing.join("\n- ")
          : "")
      );
    }

    document.getElementById("qexport").addEventListener("click", function () {
      var text = collect();
      var pre = document.getElementById("qout");
      pre.textContent = text;
      pre.classList.add("show");
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          var b = document.getElementById("qexport");
          var old = b.textContent;
          b.textContent = "✓ Copié dans le presse-papier";
          setTimeout(function () { b.textContent = old; }, 2000);
        });
      }
    });

    document.getElementById("qclear").addEventListener("click", function () {
      if (!confirm("Effacer toutes les réponses locales ?")) return;
      list.forEach(function (item) { localStorage.removeItem(KEY + item.id); });
      location.reload();
    });
  }

  function esc(s) {
    var d = document.createElement("div");
    d.textContent = s;
    return d.innerHTML;
  }
})();
