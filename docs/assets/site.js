const filters = document.querySelector(".filters");
if (filters) {
  const buttons = [...filters.querySelectorAll("button")];
  const groups = [...document.querySelectorAll("[data-group]")];
  filters.hidden = false;
  for (const button of buttons) button.addEventListener("click", () => {
    const filter = button.dataset.filter;
    for (const b of buttons) b.setAttribute("aria-pressed", String(b === button));
    for (const g of groups) g.hidden = filter !== "all" && filter !== g.dataset.group;
    const n = groups.filter(g => !g.hidden).reduce((a,g) => a + g.querySelectorAll(".card").length, 0);
    document.querySelector("#filter-status").textContent = `${n} projects shown`;
  });
}
const print = document.querySelector(".print");
if (print) {
  print.hidden = false;
  print.addEventListener("click", () => window.print());
}
