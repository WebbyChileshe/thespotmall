// Fills category.html. ?c=refrigerators shows one category; without it, every item is shown.
const chosen = CATALOG.find((category) => category.slug === new URLSearchParams(location.search).get("c"));
const shown = chosen ? [chosen] : CATALOG;
const list = shown.flatMap((category) => category.items.map((item) => ({ ...item, category })));
const title = chosen ? chosen.name : "All Products";

document.title = `${title} | The Spot Mall Zambia`;
document.querySelector("[data-title]").textContent = title;
document.querySelector("[data-crumb]").textContent = title;
document.querySelector("[data-note]").textContent = list.length
  ? `${list.length} ${list.length === 1 ? "item" : "items"}. Prices are from our recent promotions. Message us to confirm today's price and stock.`
  : "";

document.querySelector("[data-tabs]").innerHTML = `
  <li><a href="category.html"${chosen ? "" : ' aria-current="page"'}>All</a></li>` + CATALOG.map((category) => `
  <li><a href="${pageOf(category)}"${category === chosen ? ' aria-current="page"' : ""}>${thumb(category)}${esc(category.name)}</a></li>`).join("");

document.querySelector("[data-items]").innerHTML = list.map((item, i) => {
  const black = i % 2 === 1;
  const message = `Hi, I'm interested in the ${item.name} (${item.detail}). Is it in stock, and what is today's price?`;
  return `
  <li id="${item.id}">
    <a class="category${black ? " category--black" : ""}" ${whatsapp(message)}>
      <div class="category__text">
        <span class="pill${black ? "" : " pill--black"}">${esc(item.category.name)}</span>
        <h2>${esc(item.name)}</h2>
        <p>${esc(item.detail)}</p>
      </div>
      <div class="category__foot">
        <span class="category__price">${item.price}</span>
        <span class="link">WhatsApp us ${icon("arrow_forward")}</span>
      </div>
      <img${item.shape ? ` class="category__img--${item.shape}"` : ""} src="images/cutout-${item.image}.webp" alt="">
    </a>
  </li>`;
}).join("");

if (!list.length) {
  document.querySelector("[data-empty]").innerHTML = `
    <img src="images/cutout-${chosen.image}.webp" alt="">
    <div>
      <h2>Ask us about ${esc(chosen.name)}</h2>
      <p class="muted">We haven't listed these online yet. Send us a message and we'll tell you what is in the showroom, with today's prices.</p>
      <a class="btn btn--black" ${whatsapp(`Hi, which ${chosen.name} do you have in stock?`)}>${icon("chat")} Ask on WhatsApp</a>
    </div>`;
  document.querySelector("[data-empty]").hidden = false;
}

document.querySelector('[data-tabs] [aria-current]').scrollIntoView({ block: "nearest", inline: "center" });
// The items did not exist when the browser first looked for the #item in the address
if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
