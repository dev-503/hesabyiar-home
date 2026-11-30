const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const fa = (n) => Math.round(n).toLocaleString("fa-IR");
const norm = (s) => s.replace(/[۰-۹]/g, (d) => "۰۱۲۳۴۵۶۷۸۹".indexOf(d)).replace(/[٠-٩]/g, (d) => "٠١٢٣٤٥٦٧٨٩".indexOf(d))
  .replace(/ي/g, "ی").replace(/ك/g, "ک").replace(/ؤ/g, "و").replace(/‌/g, " ").toLowerCase().trim();

// ظاهر صفحه
$("#theme").addEventListener("click", () => {
  const t = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = t;
  try { localStorage.setItem("theme", t); } catch (e) {}
});
const links = $("#links"), burger = $("#burger");
const menu = (open) => { links.classList.toggle("open", open); burger.setAttribute("aria-expanded", open); };
burger.addEventListener("click", () => menu(!links.classList.contains("open")));
links.addEventListener("click", (e) => e.target.closest("a") && menu(false));
document.addEventListener("keydown", (e) => e.key === "Escape" && menu(false));

let contactVisible = false;
const sticky = () => {
  $("#nav").toggleAttribute("data-scrolled", scrollY > 10);
  $("#sticky").classList.toggle("show", scrollY > 700 && !contactVisible);
};
addEventListener("scroll", sticky, { passive: true });

if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && (e.target.classList.add("in"), io.unobserve(e.target))), { rootMargin: "0px 0px -40px" });
  $$(".reveal").forEach((el) => io.observe(el));
  new IntersectionObserver(([e]) => { contactVisible = e.isIntersecting; sticky(); }).observe($("#contact"));
} else $$(".reveal").forEach((el) => el.classList.add("in"));

// زبانه‌های تولیدی / بازرگانی
const tabs = $$('[role="tab"]');
const pick = (tab) => tabs.forEach((t) => {
  const on = t === tab; t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1;
  $("#" + t.getAttribute("aria-controls")).hidden = !on;
});
tabs.forEach((t, i) => {
  t.addEventListener("click", () => pick(t));
  t.addEventListener("keydown", (e) => {
    if (!["ArrowLeft", "ArrowRight"].includes(e.key)) return;
    const n = tabs[(i + 1) % tabs.length]; pick(n); n.focus();
  });
});

// فیلتر و جستجوی قابلیت‌ها
const mods = $$(".mod");
const filter = () => {
  const f = $('input[name="f"]:checked').value, q = norm($("#q").value);
  let shown = 0;
  mods.forEach((m) => {
    const biz = f === "all" || m.dataset.biz === "all" || m.dataset.biz === f;
    const hit = !q || norm(m.textContent).includes(q);
    m.hidden = !(biz && hit); if (!m.hidden) { shown++; m.classList.add("in"); }
    m.querySelectorAll("li").forEach((li) => li.classList.toggle("hit", !!q && norm(li.textContent).includes(q)));
  });
  $("#empty").hidden = shown > 0;
};
$("#q")?.addEventListener("input", filter);
$$('input[name="f"]').forEach((r) => r.addEventListener("change", filter));

// ماشین‌حساب بهای تمام‌شده (اعداد پول: هزار تومان، سربار: میلیون تومان)
const val = (id) => +$("#" + id).value;
const toman = (k) => fa(k * 1000) + " تومان";
const calc = () => {
  $$(".sliders output").forEach((o) => {
    const v = val(o.dataset.for), u = o.dataset.unit;
    o.textContent = u ? fa(v) + (u === "٪" ? "٪" : " " + u) : toman(v);
  });
  const m = val("m") / (1 - val("s") / 100), w = val("w"), o = (val("o") * 1000) / val("n"), c = m + w + o, pr = val("p") - c;
  $("#unit").textContent = toman(c); $("#vm").textContent = toman(m); $("#vw").textContent = toman(w); $("#vo").textContent = toman(o);
  $("#bm").style.flexGrow = m / c; $("#bw").style.flexGrow = w / c; $("#bo").style.flexGrow = o / c;
  const sign = (x) => (x < 0 ? "زیان " : "");
  $("#profit").textContent = sign(pr) + toman(Math.abs(pr));
  $("#margin").textContent = (pr < 0 ? "منفی " : "") + fa(Math.abs((pr / val("p")) * 100)) + "٪";
  // تعداد تولید = تعداد واحد سالم فروخته‌شده
  $("#month").textContent = sign(pr) + fa(Math.abs((pr * val("n")) / 1000)) + " میلیون تومان";
  ["profit", "margin", "month"].forEach((id) => $("#" + id).classList.toggle("neg", pr < 0));
};
if ($("#m")) {
  $$(".sliders input").forEach((i) => i.addEventListener("input", calc));
  calc();
}
