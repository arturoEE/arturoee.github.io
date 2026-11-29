/* Shared header + footer. Edit your name and links once, here. */
const SITE = {
  name: "Arturo di Girolamo",
  email: "mailto:arturoturmala@gmail.com",
  linkedin: "https://www.linkedin.com/in/arturo-di-girolamo-9118ba197/"
};
const onInfo = document.body.dataset.page === "info";
const arrow = '<span class="arrow">↖</span>';

/* highlight the tab for the current page (individual notes count as Notes) */
const page = document.body.dataset.page;
const tab = (name, href, label) => {
  const on = page === name || (name === "notes" && page === "note");
  return `<a${on ? ' class="current" aria-current="page"' : ""} href="${href}">${label}</a>`;
};
document.getElementById("site-header").innerHTML = `
  <a href="index.html">${SITE.name}</a>
  ${tab("info", "info.html", "Info")}
  ${tab("publications", "publications.html", "Publications")}
  ${tab("notes", "notes.html", "Notes")}`;

document.getElementById("site-footer").innerHTML = `
  <a href="${SITE.email}">Email Me! ${arrow}</a>
  <a href="${SITE.linkedin}" target="_blank" rel="noopener">Linkedin ${arrow}</a>
  ${onInfo ? "" : '<a class="last" href="info.html">Info</a>'}`;
