/* 3DTYS — yönetim paneli etkileşimleri
   (statik şablon: formlar doğrulanır, tablo işlemleri sayfa üzerinde çalışır) */
(function () {
  "use strict";

  /* Yönetim formları: doğrula → "kaydedildi" bildirimi → sıfırla */
  document.querySelectorAll(".kt-admin-form").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) {
        form.classList.add("was-validated");
        return;
      }
      form.classList.remove("was-validated");
      form.reset();
      bildirim(form.getAttribute("data-form-adi") + " kaydedildi.", "success");
    });
  });

  /* Basit bildirim kutusu (toast) */
  function bildirim(mesaj, tur) {
    var t = document.createElement("div");
    t.className = "toast align-items-center text-bg-" + (tur || "primary") + " border-0 position-fixed bottom-0 end-0 m-4";
    t.setAttribute("role", "alert");
    t.innerHTML =
      '<div class="d-flex"><div class="toast-body"><i class="bx bx-check-circle me-1"></i>' +
      mesaj +
      '</div><button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Kapat"></button></div>';
    document.body.appendChild(t);
    if (window.bootstrap && bootstrap.Toast) {
      new bootstrap.Toast(t, { delay: 3000 }).show();
      t.addEventListener("hidden.bs.toast", function () {
        t.remove();
      });
    } else {
      setTimeout(function () {
        t.remove();
      }, 3000);
    }
  }

  /* Tablodan satır silme (Ürünler / Duyurular) */
  document.querySelectorAll('[data-islem="sil"]').forEach(function (btn) {
    btn.addEventListener("click", function () {
      var tr = btn.closest("tr");
      if (tr) {
        tr.remove();
        bildirim("Kayıt listeden kaldırıldı.", "success");
      }
    });
  });

  /* Düzenle: satırdaki bilgiler ekleme formuna taşınır */
  document.querySelectorAll('[data-islem="duzenle"]').forEach(function (btn) {
    btn.addEventListener("click", function () {
      var tr = btn.closest("tr");
      if (!tr) return;
      var hedef = btn.getAttribute("data-hedef");
      if (hedef === "urun") {
        var ad = document.getElementById("uAd");
        var fiyat = document.getElementById("uFiyat");
        if (ad) ad.value = tr.getAttribute("data-ad") || "";
        if (fiyat) fiyat.value = tr.getAttribute("data-fiyat") || "";
        if (ad) ad.focus();
      } else if (hedef === "duyuru") {
        var baslik = document.getElementById("dBaslik");
        var ozet = document.getElementById("dOzet");
        if (baslik) baslik.value = tr.getAttribute("data-baslik") || "";
        if (ozet) ozet.value = tr.getAttribute("data-ozet") || "";
        if (baslik) baslik.focus();
      }
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  });

  /* Mesaj kutusu filtreleri */
  var msgFiltre = document.querySelectorAll(".kt-msg-filter");
  if (msgFiltre.length) {
    msgFiltre.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter");
        msgFiltre.forEach(function (b) {
          b.classList.remove("active", "btn-primary");
          b.classList.add("btn-outline-primary");
        });
        btn.classList.add("active", "btn-primary");
        btn.classList.remove("btn-outline-primary");
        document.querySelectorAll("#ktMesajTablo tbody tr").forEach(function (tr) {
          tr.classList.toggle("d-none", f !== "tumu" && tr.getAttribute("data-durum") !== f);
        });
      });
    });
  }

  /* Mesaj durumunu "Çözüldü" yapma */
  document.querySelectorAll("[data-msg-durum]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var id = btn.getAttribute("data-msg-id");
      var tr = document.querySelector('#ktMesajTablo tr[data-durum] button[data-bs-target="#msg-' + id + '"]');
      if (!tr) return;
      var row = tr.closest("tr");
      row.setAttribute("data-durum", "cozuldu");
      var badge = row.querySelector(".badge");
      if (badge) {
        badge.className = "badge rounded-pill bg-label-success text-capitalize";
        badge.textContent = "cozuldu";
      }
    });
  });

  /* Gösterge paneli grafikleri */
  if (window.ApexCharts && document.getElementById("ktAdminCiro")) {
    var gunler = [];
    var ciro = [];
    for (var i = 29; i >= 0; i--) {
      var d = new Date(2026, 11, 4 - i);
      gunler.push(d.getDate() + "." + (d.getMonth() + 1) + ".");
      ciro.push(Math.round(2400 + Math.sin(i / 3.2) * 900 + (29 - i) * 62));
    }
    new ApexCharts(document.getElementById("ktAdminCiro"), {
      chart: { type: "area", height: 320, fontFamily: '"Public Sans", sans-serif', toolbar: { show: false } },
      series: [{ name: "Ciro (₺)", data: ciro }],
      colors: ["#1e1f24"],
      xaxis: { categories: gunler, tickAmount: 10 },
      stroke: { curve: "smooth", width: 3 },
      fill: { type: "gradient", gradient: { shadeIntensity: 1, opacityFrom: 0.35, opacityTo: 0.04 } },
      dataLabels: { enabled: false },
      grid: { borderColor: "#e8e9ec" },
      tooltip: { theme: "light", y: { formatter: function (v) { return v.toLocaleString("tr-TR") + " ₺"; } } }
    }).render();

    new ApexCharts(document.getElementById("ktAdminKategori"), {
      chart: { type: "donut", height: 320, fontFamily: '"Public Sans", sans-serif' },
      series: [186, 62, 24, 11],
      labels: ["Yazıcı", "Filament", "Aksesuar", "Servis"],
      colors: ["#1e1f24", "#f2b90d", "#d64541", "#4a4e57"],
      plotOptions: { pie: { donut: { size: "70%" } } },
      legend: { position: "bottom" },
      dataLabels: { enabled: false },
      tooltip: { theme: "light", y: { formatter: function (v) { return "%" + v; } } }
    }).render();
  }
})();
