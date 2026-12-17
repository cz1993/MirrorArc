  const render = () => {
    const selected = nodeById.get(state.selectedId);
    const home = state.screen === "library";
    shell.dataset.screen = state.screen;
    library.hidden = !home;
    $(".center-toolbar").hidden = home;
    if (!home && state.view === "code" && !codeEligible(selected)) state.view = "metadata";
    $("#code-view-tab").hidden = home || !codeEligible(selected);
    $$("[data-section], [data-collection]").forEach((button) => {
      const active = button.dataset.section === state.section || button.dataset.collection === state.domain;
      if (active && home) button.setAttribute("aria-current", "page");
      else button.removeAttribute("aria-current");
    });
    mapView.hidden = home || state.view !== "map";
    metadataView.hidden = home || state.view !== "metadata";
    documentView.hidden = home || state.view !== "content";
    codeView.hidden = home || state.view !== "code";
    $("#fit-button").hidden = mapView.hidden;
    $(".status-bar").hidden = mapView.hidden;
    $("#selection-count").textContent = $("#saved-count").textContent = String(state.context.size);
    $$("[data-view]").forEach((button) => button.setAttribute("aria-pressed", String(button.dataset.view === state.view)));
    if (home) {
      renderLibrary();
      return;
    }
    $("#location").textContent = selected.title;
    renderInspector();
    if (state.view === "map") {
      renderGraph();
      renderStatus();
      requestAnimationFrame(fitGraph);
    } else if (state.view === "metadata") renderMetadata();
    else if (state.view === "code") renderCode();
    else renderContent();
  };

  const selectNode = (id, view) => {
    const node = nodeById.get(id);
    if (!node) return;
    if (state.screen === "library") {
      $("#graph-structure").checked = false;
      state.originId = id;
      state.origin = view === "map" ? "map" : "open";
    } else if (!view && state.view === "map") view = "map";
    state.selectedId = id;
    state.screen = "reader";
    state.view = view || (contentForPath(node.path) ? "content" : "metadata");
    closeMobilePanels();
    render();
    for (const pane of [documentView, metadataView, codeView, inspectorScroll]) pane.scrollTop = 0;
    $('[data-view][aria-pressed="true"]').focus({preventScroll: true});
  };

  const toggleContext = (id) => {
    const node = nodeById.get(id);
    if (!node) return;
    const removing = state.context.has(id);
    if (removing) state.context.delete(id);
    else state.context.add(id);
    showToast(removing ? "Removed from selection." : "Added to selection.");
    const inModal = $("#pack-modal-backdrop").classList.contains("open");
    const inspectorTop = inspectorScroll.scrollTop;
    const libraryTop = library.scrollTop;
    render();
    library.scrollTop = libraryTop;
    inspectorScroll.scrollTop = inspectorTop;
    if (inModal) {
      renderPackModal();
      ($("#pack-list button") || $("#pack-modal-close")).focus();
    } else if (state.screen === "reader") $("#context-toggle")?.focus({preventScroll: true});
    else ($$("[data-add]").find((button) => button.dataset.add === id) || $("#list-title")).focus({preventScroll: true});
  };

  const setView = (view) => {
    if (view === "code" && !codeEligible(nodeById.get(state.selectedId))) return;
    state.view = view;
    render();
    $('[data-view][aria-pressed="true"]').focus({preventScroll: true});
  };
