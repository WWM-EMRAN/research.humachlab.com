(function () {
  "use strict";

  var files = ["site", "research", "development", "projects", "opportunities", "publications", "team", "news", "contact", "member-cv"];
  var cache = {};
  var page = document.body.dataset.humachPage || "home";
  var esc = function (value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (char) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char];
    });
  };
  var arr = function (value) { return Array.isArray(value) ? value : []; };
  var matrix = function (className, columns, rows) {
    columns = columns || 7;
    rows = rows || 5;
    var dots = "";
    for (var index = 0; index < columns * rows; index += 1) {
      var signal = (index * 7 + (className || "").length * 3) % 13 < 3;
      dots += '<span class="matrix-dot' + (signal ? " is-signal" : "") + '" style="--dot-opacity:' +
        (signal ? "0.8" : (0.1 + (index % 4) * 0.045).toFixed(2)) + ';--fall-delay:' + ((index * 37) % 520) + 'ms"></span>';
    }
    return '<span class="matrix-pattern ' + esc(className || "") + '" style="--matrix-cols:' + columns +
      ';--matrix-rows:' + rows + '" data-matrix aria-hidden="true">' + dots + "</span>";
  };
  var icon = function (value) {
    var name = String(value || "bi bi-stars").split(/\s+/).pop().replace(/^bi-/, "");
    var path = /heart|activity|pulse/.test(name)
      ? "M2 12h4l2-6 4 12 2-6h8"
      : /code|terminal|laptop/.test(name)
        ? "m8 8-4 4 4 4m8-8 4 4-4 4m-3-10-2 12"
        : /book|mortarboard|journal/.test(name)
          ? "M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5zM4 5.5v16"
          : /people|person|users/.test(name)
            ? "M16 20v-1.5a4.5 4.5 0 0 0-4.5-4.5h-3A4.5 4.5 0 0 0 4 18.5V20m6-9a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7m6-6a3 3 0 0 1 0 6m2 4h.5a4 4 0 0 1 4 4v1"
            : /arrow|send|link/.test(name)
              ? "M5 19 19 5M7 5h12v12"
              : "M12 3.5 14.5 9l6 2-4.5 4 1.2 6-5.2-3-5.2 3 1.2-6-4.5-4 6-2z";
    return '<svg class="icon icon-' + esc(name) + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + path + '"/></svg>';
  };
  var external = function (url) { return /^https?:\/\//i.test(url || ""); };
  var safeUrl = function (url) { return /^(https?:\/\/|mailto:|tel:|#|\/|[a-z0-9_.-]+\.html(?:[?#]|$))/i.test(url || "") ? url : "#"; };
  var link = function (item, kind) {
    var url = safeUrl(item.url || "#");
    var out = external(url) ? ' target="_blank" rel="noopener noreferrer"' : "";
    return '<a class="button button-' + esc(item.style || kind || "outline") + '" href="' + esc(url) + '"' + out + '>' +
      (item.icon ? icon(item.icon) : "") + esc(item.label || "Explore") + '</a>';
  };
  var text = function (value, className) { return value ? '<p' + (className ? ' class="' + className + '"' : "") + '>' + esc(value) + '</p>' : ""; };
  var list = function (items, className) {
    return arr(items).length ? '<ul class="' + (className || "") + '">' + items.map(function (item) { return "<li>" + esc(item) + "</li>"; }).join("") + "</ul>" : "";
  };
  var tags = function (items) {
    return arr(items).length ? '<div class="tags">' + items.map(function (item) { return "<span>" + esc(item) + "</span>"; }).join("") + "</div>" : "";
  };
  var sectionHead = function (eyebrow, title, lead, art) {
    return '<header class="section-head' + (art ? " section-head-with-art" : "") + '"><div class="section-head-copy">' +
      '<span class="atlas-kicker">' + esc(eyebrow || "") + '</span><h2>' + esc(title || "") + '</h2>' + text(lead) +
      '</div>' + (art ? '<div class="section-art-col"><div class="section-art-wrap"><img class="section-head-art" src="' + art +
        '" alt="" aria-hidden="true" loading="lazy">' + matrix("matrix-section") + '</div></div>' : "") + '</header>';
  };
  var actions = function (items) {
    return '<div class="actions">' + arr(items).map(function (item) { return link(item); }).join("") + "</div>";
  };
  var cardGrid = function (items, className, render) {
    return '<div class="card-grid card-grid-' + esc(className || "one") + '">' + arr(items).map(function (item, index) {
      return '<div class="card-grid-item">' + render(item, index) + "</div>";
    }).join("") + "</div>";
  };
  var infoCards = function (items) {
    return cardGrid(items, "four", function (item, index) {
      return '<article class="info-card">' + matrix("matrix-card") + '<span class="card-index">' + String(index + 1).padStart(2, "0") + '</span>' +
        icon(item.icon || "bi bi-stars") + '<h3>' + esc(item.title || item.name) + '</h3>' + text(item.summary) + "</article>";
    });
  };
  var ctaBlock = function (data) {
    if (!data) return "";
    return '<section class="cta-band"><div><span class="eyebrow">' + esc(data.eyebrow) + '</span><h2>' + esc(data.title) +
      '</h2>' + text(data.text) + '</div>' + actions(data.actions) + "</section>";
  };
  var itemCard = function (item, index, detail) {
    var category = item.category || item.type || item.status || "";
    return '<article class="record-card" data-record data-tokens="' + esc(filterTokens(item)) + '">' + matrix("matrix-card") +
      '<div class="record-meta"><span>' + esc(category) + '</span><span>' + esc(item.status || item.year || "") + '</span></div>' +
      (item.image && index !== 0 ? '<img class="record-image" src="' + esc(item.image) + '" alt="' + esc(item.imageAlt || "") + '" loading="lazy">' : "") +
      '<div class="record-card-heading"><span class="record-icon">' + icon(item.icon || "bi bi-stars") + '</span><h3>' + esc(item.title || item.name) + '</h3></div>' +
      text(item.summary || item.headline) +
      (detail ? '<details><summary>More details</summary>' + text(item.details || item.abstract) +
        list(item.outputs || item.highlights) + tags(item.tags || item.interests) + "</details>" : tags(item.tags || item.interests)) +
      (item.links ? '<div class="record-links">' + arr(item.links).map(function (entry) { return link(entry); }).join("") + "</div>" : "") +
      (item.slug ? '<a class="text-link" href="member-details.html#' + esc(item.slug) + '">View profile and CV</a>' : "") + "</article>";
  };
  var teamItemCard = function (item, index) {
    var category = item.category || item.type || item.status || "";
    var name = item.name || item.title || "HUMACH team member";
    var role = item.role || item.group || "Team member";
    return '<article class="record-card team-card" data-record data-tokens="' + esc(filterTokens(item)) + '">' + matrix("matrix-card") +
      '<div class="team-card-header">' +
      (item.image ? '<img class="team-card-portrait" src="' + esc(item.image) + '" alt="' + esc(item.imageAlt || ("Portrait of " + name)) + '" loading="lazy" width="96" height="96">' : "") +
      '<div class="team-card-identity"><h3>' + esc(name) + '</h3><p class="team-card-role">' + esc(role) + '</p></div></div>' +
      '<div class="record-meta"><span>' + esc(category) + '</span><span>' + esc(item.status || "") + '</span></div>' +
      text(item.summary || item.headline) +
      (item.details || item.abstract || item.outputs || item.highlights
        ? '<details><summary>More details</summary>' + text(item.details || item.abstract) +
          list(item.outputs || item.highlights) + tags(item.interests || item.tags) + "</details>"
        : tags(item.interests || item.tags)) +
      (item.links ? '<div class="record-links">' + arr(item.links).map(function (entry) { return link(entry); }).join("") + "</div>" : "") +
      (item.slug ? '<a class="text-link" href="member-details.html#' + esc(item.slug) + '">View profile and CV</a>' : "") + "</article>";
  };
  var filterTokens = function (item) {
    return [item.category, item.type, item.status, item.statusClass, item.year, item.mode]
      .concat(arr(item.tags), arr(item.interests)).filter(Boolean).map(function (value) {
        return String(value).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
      }).join(" ");
  };
  var filterable = function (items, id, renderCard) {
    var values = {};
    arr(items).forEach(function (item) {
      [item.category, item.type, item.statusClass].concat(arr(item.tags)).filter(Boolean).forEach(function (value) { values[value] = true; });
    });
    var filters = Object.keys(values).slice(0, 12);
    return '<div class="filter-row" aria-label="Filter items"><button class="filter active" type="button" data-filter="all" aria-pressed="true">All</button>' +
      filters.map(function (value) {
        return '<button class="filter" type="button" data-filter="' + esc(value.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "")) + '" aria-pressed="false">' + esc(value) + "</button>";
      }).join("") + '</div><div class="card-grid card-grid-three records" id="' + esc(id) + '">' +
      arr(items).map(function (item, index) {
        return '<div class="card-grid-item">' + (renderCard || function (entry, itemIndex) { return itemCard(entry, itemIndex, true); })(item, index) + "</div>";
      }).join("") + "</div>";
  };
  var header = function (site) {
    var nav = arr(site.nav).map(function (item) {
      var children = arr(item.children);
      var active = item.page === page || children.some(function (child) { return child.page === page; });
      return '<li>' + (children.length
        ? '<details class="nav-group"><summary' + (active ? ' aria-current="page"' : "") + '>' + esc(item.label) + '</summary><div class="nav-submenu">' + children.map(function (child) { return '<a href="' + esc(child.url) + '"' + (child.page === page ? ' aria-current="page"' : "") + '>' + esc(child.label) + "</a>"; }).join("") + "</div></details>"
        : '<a href="' + esc(item.url) + '"' + (active ? ' aria-current="page"' : "") + '>' + esc(item.label) + "</a>") + "</li>";
    }).join("");
    return '<div class="scroll-progress" aria-hidden="true"><span id="scroll-progress"></span></div><a class="skip-link" href="#main-content">Skip to content</a><div class="utility"><div class="wrap">' +
      '<span>' + esc(site.utilityBar.text) + '</span><div>' + arr(site.utilityBar.links).map(function (entry) { return link(entry); }).join("") +
      '</div></div></div><header class="site-header"><div class="wrap header-inner"><a class="brand" href="index.html">' +
      '<img src="' + esc(site.brand.logo) + '" alt="" width="48" height="48"><span><strong>' + esc(site.brand.name) +
      '</strong><small>' + esc(site.brand.fullName) + '</small></span></a>' +
      '<button class="theme-toggle" type="button" aria-label="Switch to dark theme" aria-pressed="false"><svg class="theme-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg><span>Dark mode</span></button>' +
      '<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button><nav id="site-nav" aria-label="Main navigation"><ul>' + nav +
      '</ul><a class="button button-primary nav-join" href="' + esc(site.navCta.url) + '" target="_blank" rel="noopener noreferrer">' + esc(site.navCta.label) + "</a></nav></div></header>" +
      '<a class="scroll-top" href="#main-content" data-scroll-top aria-label="Back to top" hidden>↑</a>';
  };
  var footer = function (site) {
    return '<footer class="site-footer"><div class="wrap footer-grid"><div class="footer-about"><img src="' + esc(site.brand.footerLogo) +
      '" alt="" width="56" height="56"><p>' + esc(site.footer.about) + '</p><p>' + esc(site.footer.tagline) + '</p><a href="mailto:' +
      esc(site.brand.email) + '">' + esc(site.brand.email) + "</a></div>" +
      arr(site.footer.columns).map(function (column) {
        return '<div class="footer-column"><h2>' + esc(column.title) + '</h2><ul>' + arr(column.links).map(function (item) {
          var ext = external(item.url) ? ' target="_blank" rel="noopener noreferrer"' : "";
          return '<li><a href="' + esc(safeUrl(item.url)) + '"' + ext + ">" + esc(item.label) + "</a></li>";
        }).join("") + "</ul></div>";
      }).join("") + '</div><div class="wrap footer-bottom"><span>© ' + new Date().getFullYear() + " " +
      esc(site.footer.copyright) + '</span><span>' + esc(site.footer.credit) + "</span></div></footer>";
  };
  var hero = function (data, home) {
    return '<section class="hero ' + (home ? "home-hero" : "page-hero") + '" id="hero"><div class="wrap hero-layout"><div class="hero-copy">' +
      '<span class="eyebrow">' + esc(data.eyebrow) + '</span><h1>' + esc(data.title) + '</h1>' + text(data.lead) +
      actions(data.actions) + '</div><aside class="hero-art">' +
      (data.image ? '<img class="hero-art-image" src="' + esc(data.image) + '" alt="' + esc(data.imageAlt || "") + '" fetchpriority="high">' : "") +
      matrix("matrix-hero", 15, 11) +
      (data.panel ? '<div class="hero-art-panel"><span class="hero-art-label">' + esc(data.panel.label) + '</span><h2>' + esc(data.panel.title) + '</h2><ol>' +
        arr(data.panel.steps).map(function (step) {
          return '<li><span>' + esc(step.step) + '</span>' + esc(step.title) + "</li>";
        }).join("") + "</ol></div>" : '<span class="hero-art-mark" aria-hidden="true">' + icon("bi bi-stars") + ' HUMACH / RESEARCH</span>') +
      "</aside></div></div></section>";
  };
  var intro = function (data) {
    return '<section class="section"><div class="wrap">' + sectionHead(data.eyebrow, data.title, data.body) + infoCards(data.cards) + "</div></section>";
  };
  var renderStepList = function (items) {
    return '<ol class="step-list">' + arr(items).map(function (item, index) {
      return '<li><span>' + esc(item.step || String(index + 1).padStart(2, "0")) + '</span><div><h3>' + esc(item.title) +
        '</h3>' + text(item.summary || item.description) + "</div></li>";
    }).join("") + "</ol>";
  };
  var renderHome = function (site) {
    var research = cache.research, development = cache.development, projects = cache.projects, opportunities = cache.opportunities,
      publications = cache.publications, team = cache.team, news = cache.news;
    var s = site.snapshot;
    return hero(site.hero, true) +
      '<section class="snapshot"><div class="wrap snapshot-grid">' + arr(s.items).map(function (item) {
        return '<article class="snapshot-item"><span>' + esc(item.step) + '</span><h2>' + esc(item.title) + '</h2>' + text(item.summary) + "</article>";
      }).join("") + "</div></section>" +
       '<section class="section about-section" id="about"><div class="wrap"><div class="about-layout"><div class="about-copy"><span class="atlas-kicker">' + esc(site.about.eyebrow) +
       '</span><h2>' + esc(site.about.title) + '</h2>' + text(site.about.body) + '<div class="acronym">' +
       arr(site.about.acronym).map(function (item) { return '<div><b>' + esc(item.letter) + '</b><span>' + esc(item.word) + "</span></div>"; }).join("") +
       '</div></div><div class="about-visual"><img src="' + esc(site.about.image) + '" alt="' + esc(site.about.imageAlt) + '" loading="lazy"></div></div></div></section>' +
       '<section class="section"><div class="wrap">' + sectionHead(research.section.title, research.section.subtitle, research.section.description, "assets/img/cinematic/research-health-ai.svg") +
      cardGrid(research.items.slice(0, 6), "three", function (item, index) { return itemCard(item, index, false); }) +
      '<a class="text-link" href="research.html">Explore all research areas</a></div></section>' +
      '<section class="section tint"><div class="wrap"><div class="feature-layout"><div class="feature-copy"><span class="atlas-kicker">' + esc(site.developmentFeature.eyebrow) +
      '</span><h2>' + esc(site.developmentFeature.title) + '</h2>' + text(site.developmentFeature.body) + actions(site.developmentFeature.actions) +
       '<img class="feature-art" src="assets/img/cinematic/software-lab.svg" alt="" aria-hidden="true" loading="lazy"></div><div class="feature-cards">' +
      cardGrid(development.items.slice(0, 4), "two", function (item, index) { return itemCard(item, index, false); }) + "</div></div></section>" +
       '<section class="section"><div class="wrap">' + sectionHead(projects.section.title, projects.section.subtitle, projects.section.description, "assets/img/cinematic/prototype-workbench.svg") +
      cardGrid(projects.items.slice(0, 3), "three", function (item, index) { return itemCard(item, index, false); }) +
      '<a class="text-link" href="projects.html">Browse all projects</a></div></section>' +
       '<section class="section navy"><div class="wrap">' + sectionHead(opportunities.section.title, opportunities.section.subtitle, opportunities.section.description, "assets/img/cinematic/research-people.svg") +
      cardGrid(opportunities.items.slice(0, 3), "three", function (item, index) { return itemCard(item, index, false); }) +
      '<a class="button button-light" href="opportunities.html">Explore opportunities</a></div></section>' +
       '<section class="section tint"><div class="wrap">' + sectionHead(publications.section.title, publications.section.subtitle, publications.section.description, "assets/img/cinematic/scholarly-work.svg") +
      '<div class="publication-list">' + publications.items.slice(0, 5).map(function (item) {
        return '<article><span>' + esc(item.year) + '</span><div><h3>' + esc(item.title) + '</h3><p>' + esc(arr(item.authors).join(", ")) + '</p></div><span>' + esc(item.type) + "</span></article>";
      }).join("") + '</div><a class="text-link" href="publications.html">View publications and outputs</a></div></section>' +
       '<section class="section"><div class="wrap">' + sectionHead(team.section.title, team.section.subtitle, team.section.description, "assets/img/cinematic/research-people.svg") +
       cardGrid(team.items.slice(0, 3), "three", teamItemCard) +
      '<a class="text-link" href="team.html">Meet the team</a></div></section>' +
       '<section class="section tint"><div class="wrap">' + sectionHead(news.section.title, news.section.subtitle, news.section.description, "assets/img/cinematic/research-seminar.svg") +
      cardGrid(news.items.slice(0, 3), "three", function (item, index) { return itemCard(item, index, false); }) +
      '<a class="text-link" href="news.html">Read all updates</a></div></section>' + ctaBlock(site.cta);
  };
  var renderCollection = function (name, data, site) {
    var content = hero(data.hero, false) + intro(data.intro);
    if (name === "research") {
      content += '<section class="section" id="research-areas"><div class="wrap">' + sectionHead(data.section.title, "Research areas", data.section.description) +
        filterable(data.items, "research-directory") + '</div></section><section class="section tint"><div class="wrap">' +
        sectionHead(data.topicSection.eyebrow, data.topicSection.title, data.topicSection.lead) +
        cardGrid(data.items, "three", function (item) { return '<article class="info-card">' + icon(item.icon || "bi bi-cpu") + '<h3>' + esc(item.title) + '</h3>' + list(item.topics) + "</article>"; }) +
        sectionHead(data.pathwaySection.eyebrow, data.pathwaySection.title, data.pathwaySection.lead) + renderStepList(data.pathway) + "</div></section>";
    } else if (name === "development") {
      content += '<section class="section" id="development-directory"><div class="wrap">' + sectionHead(data.section.title, data.section.subtitle, data.section.description) +
        filterable(data.items, "development-directory") + sectionHead(data.stackSection.eyebrow, data.stackSection.title, data.stackSection.lead) +
        cardGrid(data.stack, "four", function (group) { return '<article class="info-card">' + icon(group.icon || "bi bi-boxes") + '<h3>' + esc(group.name) + '</h3>' + list(group.items) + "</article>"; }) +
        sectionHead(data.pathwaySection.eyebrow, data.pathwaySection.title, data.pathwaySection.lead) + renderStepList(data.pathway) + "</div></section>";
    } else if (name === "projects") {
      content += '<section class="section" id="project-directory"><div class="wrap">' + sectionHead(data.section.title, data.section.subtitle, data.section.description) +
        filterable(data.items, "project-directory") + sectionHead(data.workflowSection.eyebrow, data.workflowSection.title, data.workflowSection.lead) +
        renderStepList(data.workflow) + "</div></section>";
    } else if (name === "opportunities") {
      content += '<section class="section" id="opportunity-directory"><div class="wrap">' + sectionHead(data.section.title, data.section.subtitle, data.section.description) +
        cardGrid(data.items, "two", function (item, index) { return itemCard(item, index, true); }) +
        sectionHead(data.processSection.eyebrow, data.processSection.title, data.processSection.lead) + renderStepList(data.process) +
        sectionHead(data.skillSection.eyebrow, data.skillSection.title, data.skillSection.lead) +
        cardGrid(data.skillGroups, "four", function (group) { return '<article class="info-card">' + icon(group.icon || "bi bi-stars") + '<h3>' + esc(group.name) + '</h3>' + list(group.items) + "</article>"; }) + "</div></section>";
    } else if (name === "publications") {
      content += '<section class="section" id="publication-directory"><div class="wrap">' + sectionHead(data.section.title, data.section.subtitle, data.section.description) +
        filterable(data.items, "publication-directory") + sectionHead(data.typesSection.eyebrow, data.typesSection.title, data.typesSection.lead) +
        cardGrid(data.types, "four", function (item) { return '<article class="info-card">' + icon(item.icon) + '<h3>' + esc(item.name) + '</h3>' + text(item.summary) + "</article>"; }) +
        sectionHead(data.workflowSection.eyebrow, data.workflowSection.title, data.workflowSection.lead) + renderStepList(data.workflow) + "</div></section>";
    } else if (name === "team") {
      content += '<section class="section" id="team-directory"><div class="wrap">' + sectionHead(data.section.title, data.section.subtitle, data.section.description) +
        filterable(data.items, "team-directory", teamItemCard) + sectionHead(data.groupsSection.eyebrow, data.groupsSection.title, data.groupsSection.lead) +
        cardGrid(data.groups, "four", function (group) { return '<article class="info-card">' + icon(group.icon) + '<h3>' + esc(group.name) + '</h3>' + text(group.summary) + "</article>"; }) + "</div></section>";
    } else if (name === "news") {
      content += '<section class="section" id="news-directory"><div class="wrap">' + sectionHead(data.section.title, data.section.subtitle, data.section.description) +
        filterable(data.items, "news-directory") + sectionHead(data.channelsSection.eyebrow, data.channelsSection.title, data.channelsSection.lead) +
        cardGrid(data.channels, "four", function (item) { return '<article class="info-card">' + icon(item.icon) + '<h3>' + esc(item.name) + '</h3>' + text(item.summary) + "</article>"; }) +
        sectionHead(data.workflowSection.eyebrow, data.workflowSection.title, data.workflowSection.lead) + renderStepList(data.workflow) + "</div></section>";
    } else if (name === "contact") {
      content += '<section class="section" id="contact-gateway"><div class="wrap">' + sectionHead(data.gatewaySection.eyebrow, data.gatewaySection.title, data.gatewaySection.lead) +
         cardGrid(data.inquiries, "three", function (item) { return '<article class="info-card">' + icon(item.icon) + '<h3>' + esc(item.title) + '</h3>' + text(item.summary) + list(item.include) + '<div class="record-links">' + arr(item.links).map(function (entry) { return link(entry); }).join("") + "</div></article>"; }) +
        sectionHead(data.methodsSection.eyebrow, data.methodsSection.title, data.methodsSection.lead) +
        cardGrid(data.methods, "four", function (item) { return '<article class="info-card">' + icon(item.icon) + '<h3>' + esc(item.title) + '</h3>' + text(item.summary) + link({ label: item.label, url: item.url }) + "</article>"; }) +
        '<div class="contact-layout"><div class="contact-copy"><span class="atlas-kicker">' + esc(data.form.eyebrow) + '</span><h2>' + esc(data.form.title) + '</h2>' + text(data.form.description) +
        '<div class="checklist">' + arr(data.checklist).map(function (item) { return "<span>" + icon("bi bi-check2") + esc(item) + "</span>"; }).join("") + '</div></div>' +
        '<div class="contact-form-wrap"><form class="contact-form" data-email="' + esc(site.brand.email) + '"><label>' + esc(data.form.nameLabel) + '<input name="name" required autocomplete="name"></label>' +
        '<label>' + esc(data.form.emailLabel) + '<input name="email" type="email" required autocomplete="email"></label><label>' + esc(data.form.topicLabel) +
        '<select name="topic" required><option value="">Choose an inquiry</option>' + data.inquiries.map(function (item) { return '<option>' + esc(item.type) + ": " + esc(item.title) + "</option>"; }).join("") +
        '</select></label><label>' + esc(data.form.messageLabel) + '<textarea name="message" rows="5" required></textarea></label><button class="button button-primary" type="submit">' +
        esc(data.form.submitLabel) + '</button><p class="form-note">' + esc(data.form.note) + '</p></form></div></div>' +
        sectionHead(data.routesSection.eyebrow, data.routesSection.title, data.routesSection.lead) + renderStepList(data.routes) +
        sectionHead(data.processSection.eyebrow, data.processSection.title, data.processSection.lead) + renderStepList(data.process) + "</div></section>";
    }
    return content + ctaBlock(data.cta);
  };
  var renderCv = function (site) {
    var memberData = cache["member-cv"], teamData = cache.team;
    var key = decodeURIComponent(location.hash.slice(1) || new URLSearchParams(location.search).get("member") || "emran-ali");
    var profile = arr(teamData.items).find(function (item) { return item.slug === key || item.id === key; });
    var cv = arr(memberData.items).find(function (item) { return item.memberId === (profile && profile.id) || item.slug === key; });
    if (!profile || !cv) return '<section class="section"><div class="wrap"><h1>Profile not found</h1><p>Choose a member from the <a href="team.html">team directory</a>.</p></div></section>';
    var section = function (title, items, formatter) {
      if (!arr(items).length) return "";
      return '<section class="cv-section"><h2>' + esc(title) + '</h2><ol class="cv-list">' +
        arr(items).map(function (item) { return "<li>" + formatter(item) + "</li>"; }).join("") + "</ol></section>";
    };
    var cvCard = function (item) { return '<article><h3>' + esc(item.title) + '</h3><p>' + esc([item.institution || item.organization, item.period, item.provider, item.year].filter(Boolean).join(" · ")) + '</p>' + text(item.details) + "</article>"; };
    return '<section class="section cv-page"><div class="wrap"><div class="cv-top"><div>' + (profile.image ? '<img class="cv-photo" src="' + esc(profile.image) + '" alt="' + esc(profile.name) + '">' : "") +
      '<span class="eyebrow">' + esc(profile.role) + '</span><h1>' + esc(profile.name) + '</h1>' + text(cv.headline) + '<a href="team.html">Back to team</a></div><button class="button button-primary" type="button" onclick="window.print()">Print profile</button></div>' +
      section("Academic background", cv.academicInfo, cvCard) + section("Professional experience", cv.professionalExperience, cvCard) +
      section("Awards and achievements", cv.awardsAchievements, cvCard) + section("Certificates and courses", cv.certificatesCourses, cvCard) +
      section("Projects", arr(cv.projectIds).map(function (id) { return arr(cache.projects.items).find(function (item) { return item.id === id; }); }).filter(Boolean), cvCard) +
      section("Publications", arr(cv.publicationIds).map(function (id) { return arr(cache.publications.items).find(function (item) { return item.id === id; }); }).filter(Boolean), cvCard) +
      section("Activities", cv.extracurricularActivities, cvCard) + "</div></section>";
  };
  var initInteractions = function () {
    var menuToggle = document.querySelector(".menu-toggle"), nav = document.querySelector("#site-nav");
    var themeToggle = document.querySelector(".theme-toggle");
    if (themeToggle) {
      var updateThemeControl = function () {
        var dark = document.documentElement.getAttribute("data-theme") === "dark";
        themeToggle.setAttribute("aria-pressed", String(dark));
        themeToggle.setAttribute("aria-label", "Switch to " + (dark ? "light" : "dark") + " theme");
        themeToggle.querySelector("span").textContent = dark ? "Light mode" : "Dark mode";
        themeToggle.dataset.currentTheme = dark ? "dark" : "light";
      };
      updateThemeControl();
    }
    if (menuToggle && nav) menuToggle.addEventListener("click", function () {
      var open = menuToggle.getAttribute("aria-expanded") !== "true";
      menuToggle.setAttribute("aria-expanded", String(open)); nav.classList.toggle("is-open", open);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav && nav.classList.contains("is-open")) {
        nav.classList.remove("is-open"); menuToggle.setAttribute("aria-expanded", "false"); menuToggle.focus();
      }
    });
    document.querySelectorAll("[data-filter]").forEach(function (button) {
      button.addEventListener("click", function () {
        var value = button.dataset.filter;
        button.parentElement.querySelectorAll("[data-filter]").forEach(function (other) {
          other.classList.toggle("active", other === button); other.setAttribute("aria-pressed", String(other === button));
        });
        var cards = button.parentElement.nextElementSibling.querySelectorAll("[data-record]");
      cards.forEach(function (card) { card.hidden = value !== "all" && !card.dataset.tokens.split(/\s+/).includes(value); });
      });
    });
    var progress = document.querySelector("#scroll-progress");
    var scrollTop = document.querySelector("[data-scroll-top]");
    var scrollPending = false;
    var updateProgress = function () {
      if (!progress) return;
      var maxScroll = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.transform = "scaleX(" + (maxScroll > 0 ? window.scrollY / maxScroll : 0) + ")";
      if (scrollTop) scrollTop.hidden = window.scrollY < 320;
      scrollPending = false;
    };
    window.addEventListener("scroll", function () {
      if (!scrollPending) {
        scrollPending = true;
        window.requestAnimationFrame(updateProgress);
      }
    }, { passive: true });
    updateProgress();
    var revealTargets = document.querySelectorAll("#app > .section, #app > .hero, #app .record-card, #app .info-card, #app [data-matrix]");
    if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
      document.documentElement.classList.add("reveal-ready");
      var revealObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          if (entry.target.matches("[data-matrix]")) entry.target.classList.add("is-animating");
          revealObserver.unobserve(entry.target);
        });
      }, { threshold: 0.08, rootMargin: "0px 0px -5% 0px" });
      revealTargets.forEach(function (target, index) {
        target.setAttribute("data-reveal", "");
        target.style.setProperty("--reveal-delay", Math.min(index % 4, 3) * 65 + "ms");
        revealObserver.observe(target);
      });
    }
    var form = document.querySelector(".contact-form");
    if (form) form.addEventListener("submit", function (event) {
      event.preventDefault();
      var fields = new FormData(form), subject = fields.get("topic") || "HUMACH inquiry";
      location.href = "mailto:" + encodeURIComponent(form.dataset.email) + "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent("Name: " + fields.get("name") + "\nEmail: " + fields.get("email") + "\n\n" + fields.get("message"));
    });
  };
  var load = function (name) {
    return fetch("data/" + name + ".json", { cache: "no-cache" }).then(function (response) {
      if (!response.ok) throw new Error("Could not load " + name + ".json");
      return response.json();
    }).then(function (data) { cache[name] = data; return data; });
  };

  document.addEventListener("DOMContentLoaded", function () {
    Promise.all(files.map(load)).then(function () {
      var site = cache.site, data = cache[page], root = document.querySelector("#app");
      var ogTitle = document.querySelector('meta[property="og:title"]');
      document.querySelector('meta[name="keywords"]').content = site.seo.keywords;
      document.querySelector('meta[name="theme-color"]').content = site.seo.themeColor;
      document.querySelector("#shell-header").innerHTML = header(site);
      document.querySelector("#shell-footer").innerHTML = footer(site);
      root.innerHTML = page === "home" ? renderHome(site) : page === "member-details" ? renderCv(site) : renderCollection(page, data, site);
      root.setAttribute("aria-busy", "false");
      if (page === "member-details" && root.querySelector("h1")) {
        document.title = root.querySelector("h1").textContent + " | " + site.brand.name;
        if (ogTitle) ogTitle.content = document.title;
      }
      initInteractions();
    }).catch(function (error) {
      document.querySelector("#app").innerHTML = '<section class="section"><div class="wrap load-error"><h1>Content is temporarily unavailable</h1><p>' +
        esc(error.message) + '</p><button class="button button-primary" type="button" onclick="location.reload()">Try again</button></div></section>';
      document.querySelector("#app").setAttribute("aria-busy", "false");
      console.error("HUMACH data load failed:", error);
    });
  });
})();
