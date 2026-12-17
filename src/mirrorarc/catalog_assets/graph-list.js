  // The list and the diagram use the same bounded traversal and directed edges.
  const renderGraphList = (graph) => {
    const list = $("#graph-list");
    const focus = nodeById.get(state.selectedId);
    $(".structure-switch").hidden = !graph.hasStructuralChoice;
    const summary = `${graph.nodes.length} of ${graph.reachable} records within ${state.hops} ${state.hops === 1 ? "hop" : "hops"}`;
    const asList = state.graphList;
    $("#graph-summary").textContent = summary;
    $("#switch-graph").textContent = asList ? "Diagram" : "List";
    $("#switch-graph").setAttribute("aria-label", asList ? "Show diagram" : "Show relationship list");
    graphViewport.hidden = $(".legend").hidden = $("#fit-button").hidden = asList;
    list.hidden = !asList;
    if (!asList) return;
    list.innerHTML = `<div class="graph-focus"><small>Selected record</small><h2>${escapeHtml(focus.title)}</h2><p>${summary}</p></div>`;
    if (!graph.edges.length) list.insertAdjacentHTML("beforeend", "<p>No connected records in this snapshot.</p>");
    for (const edge of graph.edges) {
      const from = nodeById.get(edge.source);
      const to = nodeById.get(edge.target);
      const other = from === focus ? to : from;
      const direct = from === focus || to === focus;
      const link = document.createElement("div");
      link.className = "graph-link";
      const record = (node) => `<button type="button" data-target="${escapeHtml(node.id)}">${icon(kindIcon[node.kind] || "fileMd")}<span>${escapeHtml(node.title)}</span>${icon("right", "small")}</button>`;
      const direction = direct ? (from === focus ? "Outgoing" : "Incoming") : "From the record above";
      const review = edge.relationshipId ? edge.relationshipState : "catalog link";
      link.innerHTML = `${direct ? "" : record(from)}<small>${direction} · ${escapeHtml(edge.relation)} · ${escapeHtml(review)}</small>${record(direct ? other : to)}`;
      list.appendChild(link);
    }
    list.scrollTop = 0;
  };
  $("#graph-list").addEventListener("click", (event) => {
    const button = event.target.closest("button[data-target]");
    if (button) selectNode(button.dataset.target, "map");
  });
  $("#graph-structure").addEventListener("change", () => {
    renderGraph();
    renderStatus();
  });
  $("#switch-graph").addEventListener("click", () => {
    state.graphList = !state.graphList;
    renderGraph();
    if (!state.graphList) requestAnimationFrame(fitGraph);
  });
