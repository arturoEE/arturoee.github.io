/* ------------------------------------------------------------
   EDIT YOUR PROJECTS HERE (used by the home page and each project page)
   - slug: the project page's file name, e.g. "cardiff" -> cardiff.html
   - images: list of 1–3 items. Leave `src` empty for a placeholder,
     or put a path like "images/poster.jpg" to show a real image.
   - dark: true gives a dark placeholder (nice for mockups on black)
   - split: CSS grid columns for the image row, e.g. "1.4fr 1fr"
   - ratio: aspect ratio of the images, e.g. "16 / 10"
     (an image can override it with its own `ratio`)
   - collaborators: optional
   - details: optional list of paragraphs shown only on the project page
   - mobileFirstOnly: true shows only the first image on phones
   - moreToCome: true adds a "More to come." note at the end of the project page
   - math: optional write-up shown below the images on the project page,
     a list of { label: "short label", tex: String.raw`LaTeX` } rows
     (the page must load KaTeX — see cardiff.html)
   - writeup: optional explanation shown below the images on the project page,
     a list of blocks: { p: "paragraph" }, { ol: ["item", ...] },
     { tex: String.raw`LaTeX` }, { fig: "label" } (grey placeholder) or
     { src: "images/x.png", alt: "...", caption: "optional" } once you have the image
   - quotes: optional press quotes shown only on the project page,
     e.g. { text: "...", source: "Publication", href: "https://..." }
   ------------------------------------------------------------ */
const projects = [
  {
    title: "Cardiff", slug: "cardiff", moreToCome: true,
    year: "2026", category: "22nm Analog ASIC",
    description: "Architecture, design and tapeout in collaboration with Tim Keller of the state-of-the-art resistance-to-digital converter for implanted pressure sensing.",
    split: "1fr 1fr", ratio: "4 / 5",
    images: [
      { src: "images/cardiff-pcb.jpg", alt: "Cardiff chip wire-bonded to a test PCB" },
      { src: "images/cardiff-die.jpg", alt: "Close-up of the Cardiff die" }
    ],
    writeup: [
      { p: "Cardiff is our next-generation Bridge-to-Digital Converter (BDC) for piezo-resistive pressure sensors. Much of the architecture is based on Edinburgh, our previous generation chip." },
      { p: "There are two core architectural differences from Edinburgh." },
      { ol: [
        "The gain of the capacitively degenerated dynamic amplifier has been increased significantly to minimize the IRN since pressure sensors typically have a dR/R of about 1% as opposed to the 20% in strain sensors.",
        "Double-Settling RC Bridge is replaced with what we named the “Pre-Charge” RC Bridge."
      ] },
      { p: "The idea behind the Pre-Charge bridge originally came from feedback linearisation. We were looking at feedback linearisation for the Quarter RC Bridge (QRCB) case where only a single piezo-resistive sensor is available. In this case the bridge is not very linear with dR, but oversampling and adding a positive feedback dC improves the linearity but not the SNR or energy (Figure of Merit components)." },
      { src: "images/plots/qrcb-psd.svg", alt: "Two power spectral density plots of the single sensor RC bridge. Without feedback the 2nd harmonic sits at about -32 dB; with positive feedback it drops to about -44 dB." },
      { p: "In exploring this, we were thinking about how positive feedback might be used to improve the resolution FoM. The resolution FoM is given by:" },
      { tex: String.raw`\text{FoM} = E \cdot \sigma^2` },
      { p: "So in order to improve it, we need to improve SNR or reduce energy. Because the noise is added at the same point as the signal (for the RC Bridge) it is not possible without some noise-cancelling scheme. However, there is an intriguing way to reduce the energy." },
      { p: "Instead of modulating dC and charging the bridge over again, an alternative method to achieve positive feedback is to place a charge proportional to the digital output back onto the input capacitors and charge against that." },
      { src: "images/plots/precharge-concept.svg", alt: "Pre-Charge RC Bridge concept: a switched supply charges two variable-resistor bridge arms onto capacitors, amplifier A drives an ADC, and the ADC output goes through a G/A amplifier that places charge back on both capacitors." },
      { p: "Two interesting things happen when you do this, the first is that you get a larger amplitude signal, and the second is that the optimal sampling point of the RC Bridge shifts earlier in time (meaning less energy!)." },
      { src: "images/plots/prech-sine.svg", alt: "Pre-Charge bridge output for a sinusoidal input: the peak differential voltage grows from about 5.9 mV with no feedback to about 9.4 mV at a feedback gain of 0.8." },
      { src: "images/plots/prech-settling.svg", alt: "Pre-Charge bridge settling curves versus sample time: as feedback gain rises from 0 to 0.8 the peak, the optimal sampling point, moves from t = RC to about t = 0.53 RC." },
      { p: "The question then, is what happens to the noise? Because we are feeding back the noise from the previous sample meaning there will be some noise correlation between samples. We can solve for this by finding the fraction of variance unexplained or FVU which represents the added noise from each additional sample." },
      { p: "The autocorrelation of white noise is:" },
      { tex: String.raw`R_{xx}(\hat{\tau}) = 2kT\delta(0)` },
      { p: "and the output autocorrelation of an input autocorrelation fed through some transfer function h(t) is:" },
      { tex: String.raw`R_{yy}(\hat{\tau}) = R_{xx}(\hat{\tau})\ast h(\hat{\tau})\ast h(-\hat{\tau})` },
      { p: "Applying the RC Bridge transfer function gives the output autocorrelation of the RC Bridge:" },
      { tex: String.raw`R_{yy}(\hat{\tau}) = \frac{kT}{C}e^{\hat{\tau}/\tau}` },
      { p: "The Pearson correlation coefficient follows from the autocorrelation:" },
      { tex: String.raw`\rho(t) = \frac{\frac{kT}{C}e^{-t/(RC)}}{\frac{kT}{C}} = e^{-t/(RC)}` },
      { p: "and from it the FVU:" },
      { tex: String.raw`\text{FVU} = 1 - \rho^2(t) = 1-e^{-2t/(RC)}` },
      { p: "Multiplying the FVU by the kT/C variance gives the noise added by the Pre-Charge operation as a function of the integration time:" },
      { tex: String.raw`\sigma^2_{added}(t) = \frac{kT}{C}\cdot (1-\rho^2(t))` },
      { tex: String.raw`v_{n,added}(t) = \sqrt{\frac{kT}{C}\cdot (1-e^{-2t/(RC)})}` },
      { p: "Now we can plot the FoM versus feedback gain compared to the RC Bridge and DS-RC Bridge." },
      { src: "images/plots/prech-fom.svg", alt: "Noise, signal, energy and FoM ratios of the Pre-Charge bridge against the RC bridge and the DS-RC bridge versus feedback gain. Against the DS-RC bridge the FoM ratio passes 1 at a gain of about 0.65 and reaches about 1.3 at 0.9." }
    ]
  },
  {
    title: "Edinburgh", slug: "edinburgh", moreToCome: true,
    year: "2025", category: "22nm Analog ASIC",
    description: "Architecture, design and tapeout in collaboration with Tim Keller of the previous state-of-the-art resistance to digital converter for implanted strain & pressure sensing (succeeded by Cardiff).",
    split: "1fr 1fr", ratio: "4 / 3",
    images: [
      { src: "images/edinburgh-pcb.jpg", alt: "Edinburgh chip wire-bonded on the test board" },
      { src: "images/edinburgh-die.jpg", alt: "Close-up of the Edinburgh die" }
    ],
    mathTitle: "The Double-Settling RC Bridge",
    math: [
      { label: "RC bridge", tex: String.raw`v_{out}(x) \approx 2\alpha V_{exc}\, x e^{-x}, \qquad x = \tfrac{t}{RC}, \quad x_{opt} = 1` },
      { label: "Sample at 63%", tex: String.raw`v_1 = +\frac{2\alpha V_{exc}}{e}, \qquad V_C = V_{exc}\left(1 - e^{-1}\right) \approx 0.63\, V_{exc}` },
      { label: "Charge fully, discharge through the sensor", tex: String.raw`v_2 = -\frac{2\alpha V_{exc}}{e}` },
      { label: "Signal", tex: String.raw`v_1 - v_2 = \frac{4\alpha V_{exc}}{e} \qquad (2\times)` },
      { label: "Noise", tex: String.raw`\sigma^2_{DS} = 2\,\sigma^2_{RCB} = 2\,\frac{kT}{C} \qquad (\sqrt{2}\times)` },
      { label: "Energy", tex: String.raw`\frac{E_{DS}}{E_{RCB}} = \frac{2\,C V_{exc}^2}{2\,C V_{exc}^2\left(1 - e^{-1}\right)} \approx 1.58` },
      { label: "Figure of merit", tex: String.raw`\frac{\text{FoM}_{RCB}}{\text{FoM}_{DS}} = \frac{2^2}{2}\left(1 - e^{-1}\right) \approx 1.26, \qquad \text{FoM}_{DS} = \frac{4.66\,kT}{\alpha^2}` },
      { label: "Common-mode cancelling SPA", tex: String.raw`V_{out} = N\, v_{d}, \qquad V_{cm} \text{ cancels}, \quad N \text{ even}` },
      { label: "Edinburgh", tex: String.raw`1\,\text{nJ}\cdot\text{mmHg}^2` }
    ]
  },
  {
    title: "Handheld Magnetic Particle Spectrometer", slug: "magnetic-particle-spectrometer", moreToCome: true,
    year: "2019–2023", category: "Hardware Design",
    description: "Electrical, Mechanical, and Firmware Design+Architecture of the state of the art magnetic particle spectrometer for bio-assays. Now",
    descLink: { text: "magtection", href: "https://magtection.com" },
    split: "1fr 1fr", ratio: "2268 / 1060",
    images: [
      { src: "images/mps.png", alt: "Handheld magnetic particle spectrometer" },
      { src: "images/mps2.jpg", alt: "Handheld magnetic particle spectrometer" }
    ]
  },
  {
    title: "M3/M4 MacBook Pro", slug: "macbook-pro",
    year: "2022–2023", category: "Battery Life",
    description: "Responsible Engineer for Battery Life / Power for the MacBook Pro. System Power Lead for Mac programs.",
    quotes: [
      { text: "MacBook Pro M3 battery life tested — this blows everything else away", source: "Tom's Guide",
        href: "https://www.tomsguide.com/news/macbook-pro-m3-and-m3-max-battery-life-tested-heres-how-long-they-last" },
      { text: "I’ve tested hundreds of laptops and the Apple M3 battery life still surprised me", source: "Laptop Mag",
        href: "https://www.laptopmag.com/laptops/ive-tested-hundreds-of-laptops-and-the-apple-m3-battery-life-still-surprised-me" },
      { text: "The M4 MacBook Pro has the longest battery life ever in a Mac", source: "9to5Mac",
        href: "https://9to5mac.com/2024/10/30/m4-macbook-pro-has-the-longest-battery-life-ever-in-a-mac/" },
      { text: "I just tested the MacBook Pro M4 Pro battery — and it’s the longest-lasting laptop ever", source: "Tom's Guide",
        href: "https://www.tomsguide.com/computing/laptops/i-just-tested-the-macbook-pro-m4-pro-battery-and-its-the-longest-lasting-laptop-ever" },
      { text: "This MacBook Pro is the longest-lasting Apple laptop we've ever tested", source: "Laptop Mag",
        href: "https://www.laptopmag.com/laptops/macbooks/this-macbook-pro-is-the-longest-lasting-apple-laptop-weve-ever-tested-but-did-it-make-it-to-24-hours" },
      { text: "You will not believe the battery life on the Apple MacBook Pro 14in M4", source: "ITPro",
        href: "https://www.itpro.com/uk/hardware/laptops/you-will-not-believe-the-battery-life-on-the-apple-macbook-pro-14in-m4" },
      { text: "M3 MacBook Pro 14-Inch Real-Life Test Shows 'Epic' Battery Life", source: "BGR",
        href: "https://bgr.com/tech/m3-macbook-pro-14-inch-real-life-test-shows-epic-battery-life" },
      { text: "The MBP M3 Pro battery life is absolutely I N S A N E", source: "Reddit",
        href: "https://www.reddit.com/r/macbookpro/comments/1bz0iu0/the_mbp_m3_pro_battery_life_is_absolutely_i_n_s_a/" }
    ],
    split: "1fr 1fr 1fr", ratio: "1 / 1", mobileFirstOnly: true,
    images: [
      { src: "images/macbook-front.jpg", alt: "Space Black MacBook Pro front view" },
      { src: "images/macbook-edge.jpeg", alt: "MacBook Pro edge view" },
      { src: "images/macbook-top.jpeg", alt: "MacBook Pro top view" }
    ]
  }
];

const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;" }[c]));
const projArrow = '<span class="arrow">↖</span>';

function projectMeta(p) {
  const collab = p.collaborators
    ? `<div>${esc(p.collaborators[0])}<em>${esc(p.collaborators[1])}</em></div>` : "";
  return `<div class="meta"><div>${esc(p.year)}<em>${esc(p.category)}</em></div>${collab}</div>`;
}
function projectDesc(p) {
  return esc(p.description) + (p.descLink
    ? ` <a href="${esc(p.descLink.href)}" target="_blank" rel="noopener">${esc(p.descLink.text)} ${projArrow}</a>.` : "");
}
function projectImages(p) {
  return p.images.map(i =>
    `<div class="ph ${i.dark ? "dark" : ""}"${i.ratio ? ` style="--ratio:${i.ratio}"` : ""}>${
      i.src ? `<img src="${esc(i.src)}" alt="${esc(i.alt || p.title)}" loading="lazy">` : esc(i.label || "Image")
    }</div>`).join("");
}

/* Home page: every project, each linking to its own page */
const listEl = document.getElementById("top");
if (listEl) {
  listEl.innerHTML = projects.map(p => `
  <section class="project" style="--split:${p.split}; --ratio:${p.ratio}">
    <a class="images${p.single ? " single" : ""}${p.mobileFirstOnly ? " mobile-first-only" : ""}" href="${p.slug}.html" aria-label="${esc(p.title)}">${projectImages(p)}</a>
    <div class="caption cols">
      <div class="title"><a href="${p.slug}.html">${esc(p.title)} ${projArrow}</a></div>
      ${projectMeta(p)}
      <p class="desc" style="margin:0">${projectDesc(p)}</p>
    </div>
  </section>`).join("");
}

/* Project page: <main id="project" data-slug="..."> */
const pageEl = document.getElementById("project");
if (pageEl) {
  const idx = projects.findIndex(p => p.slug === pageEl.dataset.slug);
  const p = projects[idx];
  const next = projects[(idx + 1) % projects.length];
  document.title = `${p.title} — Arturo di Girolamo`;
  const details = (p.details || []).map(d => `<p>${esc(d)}</p>`).join("");
  const tex = t => window.katex
    ? katex.renderToString(t, { displayMode: true, throwOnError: false })
    : `<code>${esc(t)}</code>`;
  const math = (p.math || []).map(m => `
      <div class="math-row cols">
        <div></div>
        <div class="math-label">${esc(m.label)}</div>
        <div class="math-eq">${tex(m.tex)}</div>
      </div>`).join("");
  const block = b =>
    b.p ? `<p>${esc(b.p)}</p>`
    : b.ol ? `<ol>${b.ol.map(li => `<li>${esc(li)}</li>`).join("")}</ol>`
    : b.tex ? `<div class="writeup-eq">${tex(b.tex)}</div>`
    : b.src ? `<figure><img src="${esc(b.src)}" alt="${esc(b.alt || "")}" loading="lazy">${
        b.caption ? `<figcaption>${esc(b.caption)}</figcaption>` : ""}</figure>`
    : b.fig ? `<figure><div class="ph">${esc(b.fig)}</div></figure>`
    : "";
  const writeup = (p.writeup || []).map(block).join("");
  const quotes = (p.quotes || []).map(q => `
      <blockquote class="press">
        <p>“${esc(q.text)}”</p>
        <cite>${q.href ? `<a href="${esc(q.href)}" target="_blank" rel="noopener">${esc(q.source)} ${projArrow}</a>` : esc(q.source)}</cite>
      </blockquote>`).join("");
  pageEl.innerHTML = `
  <section class="project-head caption cols">
    <h1 class="title">${esc(p.title)}</h1>
    ${projectMeta(p)}
    <div class="desc"><p>${projectDesc(p)}</p>${details}</div>
  </section>
  <section class="project" style="--split:${p.split}; --ratio:${p.ratio}">
    <div class="images${p.mobileFirstOnly ? " mobile-first-only" : ""}">${projectImages(p)}</div>
  </section>
  ${math ? `<section class="math-list">
    ${p.mathTitle ? `<div class="math-row cols"><div></div><h2 class="math-title">${esc(p.mathTitle)}</h2></div>` : ""}${math}
  </section>` : ""}
  ${writeup ? `<section class="writeup cols"><div></div><div></div><div class="writeup-body">${writeup}</div></section>` : ""}
  ${quotes ? `<section class="press-list">${quotes}</section>` : ""}
  ${p.moreToCome ? `<section class="more-to-come cols"><div></div><div></div><p>More to come.</p></section>` : ""}
  <nav class="project-nav cols">
    <a href="index.html">← All projects</a>
    <div></div>
    <a href="${next.slug}.html">Next: ${esc(next.title)} ${projArrow}</a>
  </nav>`;
}
