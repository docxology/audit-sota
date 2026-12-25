// Preserve the original KaTeX nodes and their accessible MathML in the paper.
// Only expressions wider than their own column get a separate scroll affordance.
(() => {
  'use strict';
  const roots = '#paperBody, #compareView';
  const formulas = '.formula, .display-math';
  const frameClass = 'eq-frame';
  let viewer;
  function makeViewer() {
    const dialog = document.createElement('dialog');
    dialog.id = 'equationDialog';
    dialog.setAttribute('aria-labelledby','equationTitle');
    dialog.innerHTML = `
      <div class="eq-shell">
        <div class="eq-toolbar">
          <h2 id="equationTitle">Formula</h2>
          <button type="button" class="eq-fit" title="Fit to window (0)">Fit</button>
          <button type="button" class="eq-minus" aria-label="Zoom out">−</button>
          <output aria-label="Zoom level"></output>
          <button type="button" class="eq-plus" aria-label="Zoom in">+</button>
          <button type="button" class="eq-close" aria-label="Close formula" autofocus>
            <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="m4 4 12 12m0-12L4 16"/></svg>
          </button>
        </div>
        <div class="eq-viewport" tabindex="0" role="region" aria-label="Expanded formula">
          <div class="eq-page"><div class="eq-expression"></div></div>
        </div>
      </div>`;
    document.body.append(dialog);
    const get = sel => dialog.querySelector(sel);
    const display = get('.eq-viewport'), content = get('.eq-expression');
    const fit = get('.eq-fit'), less = get('.eq-minus'), more = get('.eq-plus');
    let factor = 1, fitFactor = 1, fitted = true;

    function scale(next, autoFit = false) {
      fitted = autoFit;
      factor = Math.max(fitFactor,Math.min(4,next));
      content.style.fontSize = factor*100+'%';
      get('output').textContent = Math.round(factor*100)+'%';
      fit.setAttribute('aria-pressed',String(fitted));
      less.disabled = factor <= fitFactor;
      more.disabled = factor >= 4;
      if (fitted) display.scrollTo(0,0);
    }
    function measure() {
      if (!dialog.open) return;
      content.style.fontSize = '100%';
      const rect = content.getBoundingClientRect();
      // Allow space for the padding on either side, even with scrollbars.
      const padding = parseFloat(getComputedStyle(content.parentElement).paddingLeft)*2;
      fitFactor = Math.min(1, (display.clientWidth-padding)/Math.max(1,rect.width),
        (display.clientHeight-padding)/Math.max(1,rect.height));
      scale(fitted ? fitFactor : factor, fitted);
    }
    const resize = new ResizeObserver(measure);
    fit.onclick = () => scale(fitFactor,true);
    less.onclick = () => scale(factor/1.35);
    more.onclick = () => scale(factor*1.35);
    get('.eq-close').onclick = () => dialog.close();
    dialog.addEventListener('keydown', e => {
      e.stopPropagation();
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      if (e.key === '+' || e.key === '=') more.click();
      else if (e.key === '-') less.click();
      else if (e.key === '0') fit.click();
    });
    dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
    dialog.onclose = () => {
      if (dialog.open) return;
      resize.disconnect();
      content.replaceChildren();
    };
    return eq => {
      content.replaceChildren(...Array.from(eq.childNodes,n => n.cloneNode(true)));
      fitted = true;
      dialog.showModal();
      measure();
      resize.observe(display);
      display.focus({preventScroll:true});
    };
  }

  function shade(eq) {
    const left = eq.scrollLeft;
    eq.classList.toggle('eq-left',left > 1);
    eq.classList.toggle('eq-right',eq.scrollWidth-eq.clientWidth-left > 1);
  }
  function expand(eq) {
    const frame = document.createElement(eq.matches('span') ? 'span' : 'div');
    frame.className = frameClass;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'eq-open';
    button.setAttribute('aria-haspopup','dialog');
    button.innerHTML = `<svg aria-hidden="true" viewBox="0 0 16 16" width="13" height="13">
      <path d="M9 2h5v5m-5 0 5-5M7 14H2V9m5 0-5 5"/></svg>Expand formula`;
    button.onclick = () => {
      viewer ||= makeViewer();
      viewer(eq);
    };
    eq.replaceWith(frame);
    frame.append(eq,button);
    eq.tabIndex = 0;
    eq.setAttribute('role','group');
    eq.setAttribute('aria-label','Scrollable formula');
    eq.addEventListener('scroll', onScroll, {passive:true});
  }
  function onScroll(e) { shade(e.currentTarget); }
  function collapse(eq) {
    eq.removeEventListener('scroll',onScroll);
    eq.removeAttribute('tabindex');
    eq.removeAttribute('role');
    eq.removeAttribute('aria-label');
    eq.classList.remove('eq-left','eq-right');
    eq.parentElement.replaceWith(eq);
  }
  function inspect(root) {
    if (!root.isConnected || !root.clientWidth) return;
    const add = [], remove = [], wide = [];
    for (const eq of root.querySelectorAll(formulas)) {
      if (!eq.clientWidth) continue;
      const overflow = eq.scrollWidth-eq.clientWidth;
      if (eq.parentElement.classList.contains(frameClass)) {
        if (overflow <= 1) remove.push(eq);
        else wide.push(eq);
      } else if (overflow > 3) add.push(eq);
    }
    remove.forEach(collapse);
    add.forEach(expand);
    wide.forEach(shade);
    add.forEach(shade);
  }

  // Observe only the reading surfaces. Hidden tabs and detached formula nodes
  // have no individual observers. A single frame coalesces a full tab render.
  const observed = new Map();
  function connect() {
    for (const [root,stop] of observed) {
      if (!root.isConnected) {
        stop();
        observed.delete(root);
      }
    }
    for (const root of document.querySelectorAll(roots)) {
      if (observed.has(root)) continue;
      let pending;
      function schedule() {
        pending ||= requestAnimationFrame(() => { pending = 0; inspect(root); });
      }
      const resize = new ResizeObserver(schedule);
      resize.observe(root);
      const changes = new MutationObserver(schedule);
      changes.observe(root,{subtree:true, childList:true, attributes:true, attributeFilter:['open','hidden']});
      document.fonts?.addEventListener('loadingdone',schedule);
      document.fonts?.ready.then(schedule);
      observed.set(root,() => {
        resize.disconnect();
        changes.disconnect();
        document.fonts?.removeEventListener('loadingdone',schedule);
        cancelAnimationFrame(pending);
      });
      schedule();
    }
  }
  // The comparison dialog is appended to body on demand.
  new MutationObserver(connect).observe(document.body,{childList:true});
  connect();
})();
