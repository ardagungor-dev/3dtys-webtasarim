/* 3DTYS — Rakamlarla 3DTYS sayfası grafikleri (ApexCharts, proje verileri kurgudur)
   Palet: Porima tarzı — antrasit + amber */
(function () {
  "use strict";
  if (!window.ApexCharts || !document.getElementById("chart-satis")) return;

  var ink = "#1e1f24";
  var amber = "#f2b90d";
  var grafit = "#4a4e57";
  var kirmizi = "#d64541";
  var taban = {
    chart: {
      fontFamily: '"Public Sans", sans-serif',
      toolbar: { show: false },
      animations: { enabled: !window.matchMedia("(prefers-reduced-motion: reduce)").matches }
    },
    dataLabels: { enabled: false },
    grid: { borderColor: "#e8e9ec" },
    tooltip: { theme: "light" }
  };

  /* 1) Yıllara göre yazıcı satışı (area) */
  new ApexCharts(document.querySelector("#chart-satis"), {
    ...taban,
    chart: { ...taban.chart, type: "area", height: 320 },
    series: [{ name: "Satılan Yazıcı", data: [95, 380, 1040, 1210, 1560, 847] }],
    colors: [ink],
    xaxis: { categories: ["2021", "2022", "2023", "2024", "2025", "2026*"] },
    stroke: { curve: "smooth", width: 3 },
    fill: {
      type: "gradient",
      gradient: { shadeIntensity: 1, opacityFrom: 0.35, opacityTo: 0.04 }
    },
    tooltip: { theme: "light", y: { formatter: function (v) { return v + " adet"; } } }
  }).render();

  /* 2) Kategori dağılımı (donut) */
  new ApexCharts(document.querySelector("#chart-kategori"), {
    ...taban,
    chart: { ...taban.chart, type: "donut", height: 320 },
    series: [847, 5120, 1940, 312],
    labels: ["3D Yazıcı", "Filament (spool)", "Aksesuar", "Servis İşlemi"],
    colors: [ink, amber, kirmizi, grafit],
    plotOptions: {
      pie: { donut: { size: "68%", labels: { show: true, name: { fontSize: "0.9rem" }, value: { fontSize: "1.15rem", fontWeight: 600 } } } }
    },
    legend: { position: "bottom" },
    dataLabels: { enabled: false }
  }).render();

  /* 3) En çok satan filament renkleri (yatay bar) */
  new ApexCharts(document.querySelector("#chart-renk"), {
    ...taban,
    chart: { ...taban.chart, type: "bar", height: 320 },
    series: [{ name: "Spool", data: [980, 860, 720, 540, 480, 460, 430, 390] }],
    colors: [amber],
    plotOptions: { bar: { horizontal: true, borderRadius: 6 } },
    xaxis: { categories: ["Mat Siyah", "Naturel", "Beyaz", "Kırmızı", "Adaçayı", "Gri", "Mavi", "Turuncu"] }
  }).render();

  /* 4) Atölye katılımcı trendi (line) */
  new ApexCharts(document.querySelector("#chart-atolye"), {
    ...taban,
    chart: { ...taban.chart, type: "line", height: 320 },
    series: [{ name: "Katılımcı", data: [40, 95, 180, 260, 275] }],
    colors: [grafit],
    xaxis: { categories: ["2022", "2023", "2024", "2025", "2026"] },
    stroke: { curve: "smooth", width: 3 },
    markers: { size: 5 }
  }).render();
})();
