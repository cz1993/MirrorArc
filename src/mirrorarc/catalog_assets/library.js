  // Keep the list and its scroll position while a reader or map is open.
  const library = $("#library");
  const shell = $(".app-shell");
  const records = sidebarNodes();
  const guide = nodeById.get(indexNodeId);
  const pageSize = 20;
  const sectionLabels = {overview: "Overview", all: "All records", attention: "Needs review", saved: "My selection"};
  const collectionName = (id) => productLabels.get(id) || String(id || "unclassified").replace(/[_-]/g, " ").replace(/^./, (char) => char.toUpperCase());
  const recordType = (node) => {
    if (node.layer === "L2" || node.kind === "view") return "view";
    if (node.kind === "mirror" || node.kind === "repo-note") return "mirror";
    if (node.layer === "L0" || ["source", "curated", "repo"].includes(node.kind)) return "original";
    return "other";
  };
  const statusLabel = (node) => {
    const status = normalizeState(node.state);
    if (node.attention && ["clean", "active", "current", "unknown"].includes(status)) return "Needs review";
    return (status === "clean" ? "Current" : status).replace(/^./, (char) => char.toUpperCase());
  };
  const linkTotals = new Map();
  for (const edge of baseEdges) {
    for (const id of [edge.source, edge.target]) {
      linkTotals.set(id, (linkTotals.get(id) || 0) + 1);
      const node = nodeById.get(id);
      if (node && edge.relationshipState === "invalidated" && edge.relationshipMethod !== "deterministic") {
        node.invalidatedLink = true;
        node.attention = true;
      }
    }
  }
  const groupCounts = new Map();
  for (const node of records) groupCounts.set(node.domain, (groupCounts.get(node.domain) || 0) + 1);
  if (published) {
    const links = document.createElement("div");
    links.className = "public-links";
    links.innerHTML = '<a href="./documents/">Documents</a>';
    const about = $(".demo-nav [data-project]");
    if (about) links.appendChild(about.cloneNode(true));
    $("#help-dialog .modal-body").appendChild(links);
  }
  const workspaceTitle = (guide?.title || "").replace(/^Start here\s*[—:–-]\s*/i, "");
  const evidenceWorkspace = / evidence workspace$/i.test(workspaceTitle);
  $("#cover-title").textContent = workspaceTitle.replace(/ evidence workspace$/i, "") || data.profile?.name || "My workspace";
  $("#cover-label").textContent = published ? "Interactive demo" : evidenceWorkspace ? "Evidence workspace" : "Workspace overview";
  // A single-format snapshot has no alternative record types to browse.
  $(".type-row").hidden = new Set(records.map(recordType)).size < 2;
  if (taskByPath.size) {
    $("#cover-label").textContent = "Product guide";
    const start = $("#try-example");
    if (start && taskByPath.has(start.dataset.startTask)) {
      start.addEventListener("click", () => {
        selectNode(pathToNode.get(start.dataset.startTask));
        $(".agent-pack details").open = true;
      });
    }
    $("#guide-button").firstChild.textContent = start ? "How it works " : "Find agent packs ";
    $("#cover").classList.add("task-guide");
    $("#global-search-input").placeholder = "Search guides and examples…";
  }
  $("#guide-button").hidden = !guide;
  if (guide) {
    pinnedIndex.innerHTML = `<button type="button" aria-label="Start here: INDEX.md" title="${escapeHtml(guide.title)}">${icon("book")}Workspace guide</button>`;
    pinnedIndex.querySelector("button").addEventListener("click", () => selectNode(indexNodeId));
    $("#guide-button").addEventListener("click", () => selectNode(indexNodeId));
  }
  $("#total-count").textContent = records.length;
  $("#attention-count").textContent = records.filter((node) => node.attention).length;
  for (const id of [...groupCounts.keys()].sort((a, b) => collectionName(a).localeCompare(collectionName(b)))) {
    const button = document.createElement("button");
    button.type = "button";
    button.dataset.collection = id;
    button.innerHTML = `${icon("folder")}<span>${escapeHtml(collectionName(id))}</span><span class="rail-count">${groupCounts.get(id)}</span>`;
    button.addEventListener("click", () => navigate("collection", id));
    collectionScroll.appendChild(button);
  }
  if (!groupCounts.size) collectionScroll.textContent = "No collections yet";
  $$("[data-icon]").forEach((element) => element.innerHTML = icon(element.dataset.icon));
  if (/Mac|iPhone|iPad/.test(navigator.platform)) $("#shortcut").textContent = "⌘ K";

  const recordMarkup = (node) => {
    const id = escapeHtml(node.id);
    const title = escapeHtml(node.title);
    const type = recordType(node);
    const selected = state.context.has(node.id);
    const collection = escapeHtml(collectionName(node.domain));
    const links = linkTotals.get(node.id) || 0;
    const task = taskByPath.get(node.path);
    const typeLabel = node.layer === "L2" ? "Knowledge view" : (kindLabel[node.kind] || node.subtitle);
    const detail = task ? `${task.entry === node.path ? "Practice" : "Test case"} · Agent context included` : typeLabel;
    return `<tr class="entity-row">
      <td><button type="button" class="record-button" data-open="${id}" title="${escapeHtml(node.path || node.title)}">
        <span class="file-symbol ${type}">${icon(type === "other" ? kindIcon[node.kind] || "fileMd" : type)}</span>
        <span class="record-copy"><span class="row-label">${title}</span><small>${escapeHtml(detail)}<span class="compact-domain"> · ${collection}</span></small></span>
      </button></td>
      <td>${collection}</td>
      <td><span class="record-status ${node.attention ? "attention" : "calm"}">${escapeHtml(statusLabel(node))}</span></td>
      <td><button type="button" class="link-count" data-map="${id}" aria-label="Map ${links} links for ${title}" title="Open relationship map">${icon("graph")}${links}</button></td>
      <td><button type="button" class="select-record" data-add="${id}" aria-pressed="${selected}" title="${selected ? "Remove from" : "Add to"} selection" aria-label="${selected ? "Remove" : "Add"} ${title} ${selected ? "from" : "to"} selection">${icon(selected ? "check" : "plus")}</button></td>
    </tr>`;
  };
  const renderLibrary = () => {
    const query = state.search.trim().toLowerCase();
    const title = state.domain ? collectionName(state.domain) : sectionLabels[state.section];
    const overview = state.section === "overview" && !query;
    $("#location").textContent = title;
    $("#cover").hidden = !overview;
    const tasksOnly = overview && taskByPath.size > 0;
    $("#list-title").textContent = query ? "Search results" : tasksOnly ? "Practices" : overview ? "Records" : title;
    const source = state.section === "saved" ? Array.from(state.context, (id) => nodeById.get(id)) : records;
    const matches = source.filter((node) =>
      (!tasksOnly || taskByPath.get(node.path)?.entry === node.path) &&
      (!state.domain || node.domain === state.domain) &&
      (state.section !== "attention" || node.attention) &&
      (state.recordType === "all" || state.recordType === recordType(node)) &&
      (!query || [node.title, node.path, node.domain, node.subtitle, node.sourceId, node.state,
        taskByPath.has(node.path) ? stripFrontmatter(contentForPath(node.path)?.text) : ""].some((value) => String(value || "").toLowerCase().includes(query))) &&
      matchesFilters(node)
    );
    if (state.sort) matches.sort((a, b) => state.sort * a.title.localeCompare(b.title, undefined, {numeric: true}));
    $("#sort-name").parentElement.setAttribute("aria-sort", state.sort === 1 ? "ascending" : state.sort === -1 ? "descending" : "none");
    $("#match-count").textContent = String(matches.length);
    const filterCount = state.filters.size + Number(Boolean(state.relationshipFilter));
    $("#filter-count").textContent = filterCount ? String(filterCount) : "";
    $("#applied-filters").innerHTML = "";
    const chips = [...$$("[data-filter]:checked")].map((input) => [input.parentElement.textContent, input]);
    if (state.relationshipFilter) chips.push([state.relationshipFilter, $("#relationship-filter")]);
    for (const [label, input] of chips) {
      const button = document.createElement("button");
      button.type = "button";
      button.innerHTML = `${escapeHtml(label)} ${icon("close", "small")}`;
      button.setAttribute("aria-label", `Remove ${label} filter`);
      button.addEventListener("click", () => {
        if (input.tagName === "SELECT") input.value = "";
        else input.checked = false;
        input.dispatchEvent(new Event("change"));
        $("#filter-button").focus();
      });
      $("#applied-filters").appendChild(button);
    }
    $$("[data-type]").forEach((button) => button.setAttribute("aria-pressed", String(state.recordType === button.dataset.type)));
    const hidden = data.hidden_counts?.total || 0;
    const notes = [];
    if (hidden) notes.push(`This snapshot omits ${hidden} records. Regenerate the catalog with a larger item limit.`);
    if (data.errors.length || data.warnings.length) notes.push(`Catalog report · ${data.errors.length} errors, ${data.warnings.length} warnings. Run mirrorarc status for details.`);
    if (state.section === "saved") notes.push("This selection lives in this tab. Export a manifest before reloading.");
    $("#list-note").textContent = notes.join(" ");
    state.page = Math.min(state.page, Math.max(0, Math.ceil(matches.length / pageSize) - 1));
    const start = state.page * pageSize;
    $("#record-list").innerHTML = matches.slice(start, start + pageSize).map(recordMarkup).join("");
    $(".records").hidden = !matches.length;
    $("#pages").hidden = matches.length <= pageSize;
    $("#page-label").textContent = `${start + 1}–${Math.min(start + pageSize, matches.length)} of ${matches.length}`;
    $("#previous-page").disabled = !state.page;
    $("#next-page").disabled = start + pageSize >= matches.length;
    $("#empty").hidden = Boolean(matches.length);
    const noSaved = state.section === "saved" && !state.context.size;
    const filtered = Boolean(query || filterCount || state.recordType !== "all");
    const clear = filtered && !noSaved;
    $("#empty-title").textContent = noSaved ? "Your selection is empty" : clear ? "No matching records" : state.section === "attention" ? "No records need review" : "No records yet";
    $("#empty-copy").textContent = noSaved ? "Use the plus beside any record to add it here." : clear ? "Try a shorter search or remove a filter." : records.length ? "Browse all records in this snapshot." : "Sync your workspace and regenerate the catalog.";
    $("#reset-search").textContent = clear ? "Clear search and filters" : "Browse all records";
    $("#reset-search").hidden = !records.length && !clear;
    $("#reset-search").onclick = () => navigate(clear ? state.section : "all", clear ? state.domain : "");
  };

  const showLibrary = (restore = false) => {
    state.screen = "library";
    closeMobilePanels();
    render();
    if (restore) {
      const target = $$("[data-open], [data-map]").find((button) => button.dataset[state.origin] === state.originId);
      (target || (state.originId === indexNodeId && !$("#cover").hidden ? $("#guide-button") : $("#list-title"))).focus({preventScroll: true});
    } else library.scrollTop = 0;
  };
  const setFiltersOpen = (open) => {
    $("#filter-popover").hidden = !open;
    $("#filter-button").setAttribute("aria-expanded", String(open));
  };
  const resetFilters = () => {
    state.filters.clear();
    state.relationshipFilter = "";
    $$("[data-filter]").forEach((input) => input.checked = false);
    $("#relationship-filter").value = "";
    setFiltersOpen(false);
  };
  const navigate = (section, domain = "") => {
    resetFilters();
    Object.assign(state, {section, domain, page: 0, recordType: "all", search: "", sort: 0});
    $("#global-search-input").value = "";
    showLibrary();
    (section === "overview" ? $("#cover-title") : $("#list-title")).focus({preventScroll: true});
  };
  $$("[data-section]").forEach((button) => button.addEventListener("click", () => navigate(button.dataset.section)));
  $("#back").addEventListener("click", () => showLibrary(true));
  $("#brand-home").addEventListener("click", () => navigate("overview"));
  $("#home-link").addEventListener("click", () => navigate("overview"));
  $("#filter-button").addEventListener("click", () => setFiltersOpen($("#filter-popover").hidden));
  $("#reset-filters").addEventListener("click", () => { resetFilters(); state.page = 0; renderLibrary(); $("#filter-button").focus(); });
  $$("[data-filter]").forEach((input) => input.addEventListener("change", () => {
    input.checked ? state.filters.add(input.dataset.filter) : state.filters.delete(input.dataset.filter);
    state.page = 0;
    renderLibrary();
  }));
  const relationshipFilter = $("#relationship-filter");
  for (const relation of Array.from(new Set(baseEdges.map((edge) => edge.relation))).sort()) {
    relationshipFilter.add(new Option(relation, relation));
  }
  relationshipFilter.addEventListener("change", () => {
    state.relationshipFilter = relationshipFilter.value;
    state.page = 0;
    renderLibrary();
  });
  $("#global-search-input").addEventListener("input", (event) => {
    state.search = event.target.value;
    state.page = 0;
    showLibrary();
  });
  $$("[data-type]").forEach((button) => button.addEventListener("click", () => {
    state.recordType = button.dataset.type;
    state.page = 0;
    renderLibrary();
  }));
  $("#sort-name").addEventListener("click", () => {
    state.sort = state.sort === 1 ? -1 : 1;
    state.page = 0;
    renderLibrary();
  });
  for (const direction of ["previous", "next"]) {
    $(`#${direction}-page`).addEventListener("click", () => {
      state.page += direction === "next" ? 1 : -1;
      renderLibrary();
      $("#list-title").focus();
      $("#list-title").scrollIntoView({block: "start"});
    });
  }
  $("#record-list").addEventListener("click", (event) => {
    const action = event.target.closest("button")?.dataset;
    if (!action) return;
    if (action.add) toggleContext(action.add);
    else selectNode(action.open || action.map, action.map ? "map" : undefined);
  });
