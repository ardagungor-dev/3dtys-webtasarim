/* Katman3D — ön yüz etkileşimleri (vanilla JS, sunucu kodu yoktur) */
(function () {
  "use strict";

  /* Yıl bilgisi (footer) */
  document.querySelectorAll(".kt-year").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* Navbar gölgesi (kaydırınca) */
  var nav = document.querySelector(".kt-nav");
  if (nav) {
    var onScroll = function () {
      nav.classList.toggle("kt-nav-scrolled", window.scrollY > 8);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Scroll ile beliren animasyonlar (.reveal) */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            en.target.classList.add("in");
            io.unobserve(en.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    reveals.forEach(function (el) {
      io.observe(el);
    });
  } else {
    reveals.forEach(function (el) {
      el.classList.add("in");
    });
  }
  /* Güvenlik ağı: her koşulda 3 sn sonra tüm içerik görünür */
  setTimeout(function () {
    reveals.forEach(function (el) {
      el.classList.add("in");
    });
  }, 3000);

  /* Sayaç animasyonu (data-count) */
  var counters = document.querySelectorAll("[data-count]");
  var animate = function (el) {
    var hedef = parseInt(el.getAttribute("data-count"), 10) || 0;
    var azalt = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (azalt) {
      el.textContent = hedef.toLocaleString("tr-TR");
      return;
    }
    var baslangic = null;
    var sure = 1400;
    var step = function (ts) {
      if (!baslangic) baslangic = ts;
      var p = Math.min((ts - baslangic) / sure, 1);
      var deger = Math.floor(hedef * (1 - Math.pow(1 - p, 3)));
      el.textContent = deger.toLocaleString("tr-TR");
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if ("IntersectionObserver" in window && counters.length) {
    var io2 = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            animate(en.target);
            io2.unobserve(en.target);
          }
        });
      },
      { threshold: 0.4 }
    );
    counters.forEach(function (el) {
      io2.observe(el);
    });
  } else {
    counters.forEach(animate);
  }

  /* Ürün galerisi: küçük resme tıklayınca ana görsel değişir */
  var anaGorsel = document.getElementById("ktGaleriAna");
  if (anaGorsel) {
    document.querySelectorAll(".kt-thumb").forEach(function (btn) {
      btn.addEventListener("click", function () {
        anaGorsel.src = btn.getAttribute("data-src");
        document.querySelectorAll(".kt-thumb").forEach(function (b) {
          b.classList.remove("active");
        });
        btn.classList.add("active");
      });
    });
  }

  /* "Sepete Ekle" bildirimi */
  document.querySelectorAll(".kt-sepet-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var urun = btn.getAttribute("data-urun") || "Ürün";
      var alan = document.createElement("div");
      alan.className = "toast align-items-center text-white bg-success border-0 position-fixed bottom-0 end-0 m-4";
      alan.setAttribute("role", "alert");
      alan.setAttribute("aria-live", "assertive");
      alan.setAttribute("aria-atomic", "true");
      alan.innerHTML =
        '<div class="d-flex"><div class="toast-body"><i class="bx bx-check-circle me-1"></i>' +
        urun +
        " sepete eklendi.</div>" +
        '<button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Kapat"></button></div>';
      document.body.appendChild(alan);
      if (window.bootstrap && bootstrap.Toast) {
        new bootstrap.Toast(alan, { delay: 3600 }).show();
        alan.addEventListener("hidden.bs.toast", function () {
          alan.remove();
        });
      } else {
        setTimeout(function () {
          alan.remove();
        }, 3600);
      }
    });
  });

  /* Şikayet & Öneri Formu: doğrulama + müşteri temsilcisine iletme mantığı
     Sunucu kodu YOKTUR; mesaj tarayıcıda saklanır ve e-posta akışı simüle edilir. */
  var form = document.getElementById("sikayetForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      e.stopPropagation();
      if (!form.checkValidity()) {
        form.classList.add("was-validated");
        return;
      }
      var mesaj = {
        ad: document.getElementById("fAd").value.trim(),
        eposta: document.getElementById("fEposta").value.trim(),
        konu: document.getElementById("fKonu").value.trim(),
        metin: document.getElementById("fMesaj").value.trim(),
        tarih: new Date().toISOString().slice(0, 10),
        durum: "yeni",
      };
      try {
        var kayitlar = JSON.parse(localStorage.getItem("kt-mesajlar") || "[]");
        kayitlar.push(mesaj);
        localStorage.setItem("kt-mesajlar", JSON.stringify(kayitlar));
      } catch (err) {
        /* localStorage kapalıysa sessizce geç */
      }
      form.classList.remove("was-validated");
      form.reset();
      var basarili = document.getElementById("formBasarili");
      if (basarili) basarili.classList.remove("d-none");
      basarili && basarili.scrollIntoView({ behavior: "smooth", block: "center" });
    });
  }
})();
