const fr = document.documentElement.lang === "fr";
const finder = document.querySelector(".finder");
if (finder) {
  const buttons = [...finder.querySelectorAll("button")];
  const groups = [...document.querySelectorAll("[data-group]")];
  const switcher = document.querySelector(".language");
  const alternate = switcher.href;
  const query = finder.querySelector("input");
  const normalize = text => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
  const cards = [...document.querySelectorAll(".card")].map(card =>
    [card, normalize(card.closest(".category").querySelector("h2").textContent + " " + card.textContent + " " + card.dataset.keywords)]);
  query.value = new URLSearchParams(location.search).get("q") || "";
  function show() {
    const state = (query.value ? "?q=" + encodeURIComponent(query.value) : "") + location.hash;
    switcher.href = alternate + state;
    if (state !== location.search + location.hash) history.replaceState(null, "", location.pathname + state);
    const active = groups.find(g => g.id === location.hash.slice(1));
    const category = active?.dataset.group || "all";
    const words = normalize(query.value.trim()).split(/\s+/);
    let count = 0;
    for (const button of buttons)
      button.setAttribute("aria-pressed", String(button.dataset.filter === category));
    for (const [card, text] of cards) {
      card.hidden = (active && card.dataset.category !== category) || !words.every(w => text.includes(w));
      if (!card.hidden) count++;
    }
    for (const group of groups) group.hidden = !group.querySelector(".card:not([hidden])");
    finder.querySelector("#filter-status").textContent = count
      ? count + (fr ? " projet" : " project") + (count === 1 ? "" : "s")
      : fr ? "Aucun résultat. Modifiez la recherche ou le domaine." : "No matches. Clear the search or choose another field.";
  }
  for (const button of buttons) button.addEventListener("click", () => {
    const id = groups.find(g => g.dataset.group === button.dataset.filter)?.id;
    history.replaceState(null, "", location.pathname + location.search + (id ? "#" + id : ""));
    show();
  });
  finder.hidden = false;
  query.addEventListener("input", show);
  window.addEventListener("hashchange", show);
  window.addEventListener("pageshow", show);
  show();
}
const print = document.querySelector(".print");
if (print) {
  print.hidden = false;
  print.addEventListener("click", () => window.print());
}
