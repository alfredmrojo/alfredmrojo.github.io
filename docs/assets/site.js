const finder = document.querySelector(".finder");
if (finder) {
  const buttons = [...finder.querySelectorAll("button")];
  const groups = [...document.querySelectorAll("[data-group]")];
  const query = finder.querySelector("input");
  const normalize = text => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
  const cards = [...document.querySelectorAll(".card")].map(card =>
    [card, normalize(card.dataset.category + " " + card.textContent)]);
  function show() {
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
      ? count + (count === 1 ? " project" : " projects")
      : "No matches. Clear the search or choose another field.";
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
