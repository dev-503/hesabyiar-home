// نمونه برنامه اقساط (کارمزد ساده ماهانه، تاریخ شمسی)
(() => {
  const $ = (s) => document.querySelector(s);
  const fa = (n) => Math.round(n).toLocaleString("fa-IR");
  const parts = new Intl.DateTimeFormat("en-US-u-ca-persian", { year: "numeric", month: "numeric", day: "numeric" }).formatToParts(new Date());
  const get = (t) => parseInt(parts.find((p) => p.type === t).value, 10);
  const Y = get("year"), M = get("month"), D = get("day");
  const dg = (n, w = 2) => String(n).padStart(w, "0").replace(/\d/g, (d) => "۰۱۲۳۴۵۶۷۸۹"[d]);
  const due = (k) => {
    const t = M - 1 + k, y = Y + Math.floor(t / 12), m = (t % 12) + 1;
    return `${dg(y, 4)}/${dg(m)}/${dg(Math.min(D, m <= 6 ? 31 : m <= 11 ? 30 : 29))}`;
  };
  const val = (id) => +$("#" + id).value;
  const run = () => {
    const price = val("price"), down = (price * val("down")) / 100, n = val("count"), rest = price - down;
    const fee = (rest * val("fee") * n) / 100, total = rest + fee;
    // مبلغ‌ها میلیون تومان؛ هر قسط به هزار تومان گرد می‌شود و باقی‌مانده روی قسط آخر می‌رود
    const totalT = Math.round(total * 1e6), eachT = Math.floor(totalT / n / 1000) * 1000;
    const each = eachT / 1e6, last = (totalT - eachT * (n - 1)) / 1e6;
    const money = (x) => fa(x * 1e6) + " تومان";
    $("#o-price").textContent = money(price); $("#o-down").textContent = fa(val("down")) + "٪ · " + money(down);
    $("#o-count").textContent = fa(n) + " ماه"; $("#o-fee").textContent = val("fee").toLocaleString("fa-IR") + "٪";
    $("#each").textContent = money(each); $("#sum").textContent = money(down + total); $("#feeall").textContent = money(fee);
    $("#plan").replaceChildren(...Array.from({ length: n }, (_, i) => {
      const tr = document.createElement("tr");
      [fa(i + 1), due(i + 1), money(i === n - 1 ? last : each)].forEach((v) => (tr.insertCell().textContent = v));
      return tr;
    }));
  };
  document.querySelectorAll(".sliders input").forEach((i) => i.addEventListener("input", run));
  run();
})();
