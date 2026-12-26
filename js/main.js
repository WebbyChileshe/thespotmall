document.documentElement.classList.add("js");

const WHATSAPP = "260969235425";
const esc = (text) => text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
const icon = (name) => `<span class="icon" aria-hidden="true">${name}</span>`;
const whatsapp = (text) => `href="https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text)}" target="_blank" rel="noopener"`;
const pageOf = (category) => `category.html?c=${category.slug}`;
const thumb = (category) => `<img src="images/cutout-${category.image}.webp" alt="" loading="lazy">`;

// Phone menu: each category drops down to show its items
document.querySelector("[data-menu-categories]").innerHTML = CATALOG.map((category) => `
  <details name="menu-categories">
    <summary>${thumb(category)}<span>${esc(category.name)}</span>${icon("chevron_right")}</summary>
    <ul>
      ${category.items.map((item) => `<li><a href="${pageOf(category)}#${item.id}"><span>${esc(item.name)}</span><b>${item.price}</b></a></li>`).join("")}
      <li><a class="menu-all" href="${pageOf(category)}">${category.items.length ? "View all" : "See"} ${esc(category.name)} ${icon("arrow_forward")}</a></li>
    </ul>
  </details>`).join("");

// Desktop menu: a panel with every category
const panel = document.getElementById("category-panel");
const panelToggle = document.querySelector(".nav__categories");
panel.innerHTML = `<ul class="container">${CATALOG.map((category) => `
  <li><a href="${pageOf(category)}">${thumb(category)}<span>${esc(category.name)}</span></a></li>`).join("")}</ul>`;

function setPanel(open) {
  panel.hidden = !open;
  panelToggle.setAttribute("aria-expanded", String(open));
}
panelToggle.addEventListener("click", () => setPanel(panel.hidden));

const toggle = document.querySelector(".nav-toggle");
const nav = document.getElementById("nav");

function setMenu(open) {
  nav.classList.toggle("is-open", open);
  document.body.classList.toggle("menu-open", open);
  toggle.setAttribute("aria-expanded", String(open));
}
toggle.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));

document.addEventListener("click", (event) => {
  if (event.target.closest(".site-header a") || !event.target.closest(".site-header")) { setMenu(false); setPanel(false); }
});
document.addEventListener("keydown", (event) => {
  if (event.key !== "Escape") return;
  if (nav.classList.contains("is-open")) { setMenu(false); toggle.focus(); }
  if (!panel.hidden) { setPanel(false); panelToggle.focus(); }
});
matchMedia("(max-width: 767px)").addEventListener("change", () => { setMenu(false); setPanel(false); });

// Hero showcase: moves to the next product on its own and shows its name
const slides = [...document.querySelectorAll(".showcase__slide")];
if (slides.length) {
  const slideName = document.querySelector(".showcase__name");
  let current = 0;
  setInterval(() => {
    if (document.hidden) return;
    current = (current + 1) % slides.length;
    slides.forEach((slide, i) => {
      slide.classList.toggle("is-active", i === current);
      slide.setAttribute("aria-hidden", String(i !== current));
    });
    slideName.textContent = slides[current].alt;
  }, 3500);
}

document.querySelector("[data-year]").textContent = new Date().getFullYear();
