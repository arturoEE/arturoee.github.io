/* Shared header + footer. Edit your name and links once, here. */
const SITE = {
  name: "Arturo di Girolamo",
  email: "mailto:arturoturmala@gmail.com",
  linkedin: "https://www.linkedin.com/in/arturo-di-girolamo-9118ba197/"
};
const onInfo = document.body.dataset.page === "info";
const arrow = '<span class="arrow">↖</span>';

document.getElementById("site-header").innerHTML = `
  <a href="index.html">${SITE.name}</a>
  <a class="nav-info" href="info.html">Info</a>
  <a href="publications.html">Publications</a>
  <a href="notes.html">Notes</a>`;

document.getElementById("site-footer").innerHTML = `
  <a href="${SITE.email}">Email Me! ${arrow}</a>
  <a href="${SITE.linkedin}" target="_blank" rel="noopener">Linkedin ${arrow}</a>
  <span>Everything is a remix.</span>
  ${onInfo ? "" : '<a class="last" href="info.html">Info</a>'}`;
