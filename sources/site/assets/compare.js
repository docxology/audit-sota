// Compare the published texts directly. A shared reference or topic is the
// only relationship shown; arbitrary pairs can be opened as well.
function makeComparison({byId, related, style, prose, link, papers, repo, commit, onPair, onClose}) {
  const dialog = document.createElement('dialog');
  dialog.id = 'comparison';
  dialog.setAttribute('aria-labelledby', 'compareTitle');
  dialog.innerHTML = `
    <div class="cmp-shell">
      <div class="cmp-bar">
        <h2 id="compareTitle">Compare</h2>
        <button class="cmp-change" type="button">Change paper</button>
        <button class="cmp-copy" type="button" aria-live="polite">Copy link</button>
        <button class="cmp-close" type="button" aria-label="Close comparison" autofocus>
          <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="m4 4 12 12m0-12L4 16"/></svg>
        </button>
      </div>
      <div class="cmp-choose" hidden>
        <label for="compareSearch">Choose a second paper</label>
        <div class="cmp-search">
          <input type="search" id="compareSearch" placeholder="Search by title or field" autocomplete="off" spellcheck="false">
          <button type="button" class="cmp-cancel">Cancel</button>
        </div>
        <span class="cmp-found" role="status"></span>
      </div>
      <div class="cmp-controls">
        <div class="cmp-aspects" role="group" aria-label="Compare by"></div>
        <select aria-label="Compare by"></select>
        <div class="cmp-jump" role="group" aria-label="Jump to paper"></div>
      </div>
      <div id="compareView" role="region" tabindex="0"></div>
    </div>`;
  document.body.append(dialog);

  const get = selector => dialog.querySelector(selector);
  const view = get('#compareView');
  const picker = get('.cmp-choose'), search = get('#compareSearch');
  const change = get('.cmp-change'), share = get('.cmp-copy');
  const controls = get('.cmp-controls'), select = get('select');
  const close = get('.cmp-close');
  let first, second, current = 'summary', timer;
  const scroll = new Map();
  const node = (tag, text, cls) => {
    const n = document.createElement(tag);
    if (text) n.textContent = text;
    if (cls) n.className = cls;
    return n;
  };
  const button = (label, action) => {
    const b = node('button', label);
    b.type = 'button';
    b.onclick = action;
    return b;
  };
  const source = path => repo + '/blob/' + commit + '/' + path;
  function render(where, text, id) {
    // Local references belong to this column's paper, not to the underlying drawer.
    const absolute = text.replace(/\]\((?!https?:\/\/)([^)\s]+)\)/gi, (_, path) => {
      const url = new URL(path,source('problems/' + id + '/README.md'));
      if (url.pathname.endsWith('/')) url.pathname = url.pathname.replace('/blob/','/tree/');
      return '](' + url.href + ')';
    });
    prose(where, absolute);
  }

  const aspects = [
    ['summary', 'Results'], ['question', 'Original question'], ['result', 'Full statement'],
    ['idea', 'Proof idea'], ['open', 'Further questions'], ['lean', 'Lean']
  ];
  for (const [key, label] of aspects) {
    const b = button(label, () => switchAspect(key));
    b.dataset.aspect = key;
    b.setAttribute('aria-controls','compareView');
    get('.cmp-aspects').append(b);
    select.add(new Option(label, key));
  }
  select.onchange = () => switchAspect(select.value);

  function jump(index) {
    const column = view.querySelectorAll('.cmp-column')[index];
    view.scrollTop += column.getBoundingClientRect().top - view.getBoundingClientRect().top;
    column.focus({preventScroll:true});
  }
  for (const [i, letter] of ['A','B'].entries()) {
    const b = button(letter, () => jump(i));
    b.setAttribute('aria-label','Jump to paper ' + letter);
    get('.cmp-jump').append(b);
  }
  function titles(record, index) {
    const head = node('div','','cmp-head');
    const [field, hue] = style[record.field];
    head.style.setProperty('--cmp-color', hue);
    head.append(node('span', (index ? 'B' : 'A') + '  ·  ' + field), node('h3', record.title));
    return head;
  }
  function column(id, index) {
    const paper = papers[id], record = byId.get(id);
    const root = 'problems/' + id + '/';
    const part = node('section','','cmp-column');
    part.tabIndex = -1;
    const head = titles(record,index);
    head.lastElementChild.id = 'cmp-paper-' + index;
    part.setAttribute('aria-labelledby',head.lastElementChild.id);
    part.append(head);
    const content = node('div','','cmp-content');
    const text = value => render(content, value, id);
    const sources = node('div','','cmp-sources');
    const ref = (label,path) => sources.append(link(label+' ↗',path.endsWith('.pdf')?path:source(path)));
    if (current === 'summary') {
      text(record.summary);
      ref('Paper PDF',root + id + '.pdf');
      ref('Guide',root + 'GUIDE.pdf');
    } else if (current === 'open') {
      if (!paper.open.length) content.append(node('p','No further questions are listed for this paper in the catalogue.','cmp-muted'));
      paper.open.forEach((q,i) => {
        const path = paper.openSources[i];
        text(q);
        const a = link((path.includes('GUIDE.pdf')?'Guide':'Paper')+' · p. ' + path.split('#page=')[1] + ' ↗',path);
        a.className = 'cmp-page';
        content.append(a);
      });
    } else if (current === 'lean') {
      text(paper.scope);
      for (const d of paper.declarations) {
        const a = link('',source(root + d.path));
        a.className = 'cmp-decl';
        a.append(node('span',d.description + ' ↗'), node('code',d.name));
        content.append(a);
      }
      ref('Formalization notes',root + 'lean/README.md');
    } else {
      if (paper[current]) text(paper[current]);
      else content.append(node('p','See the paper for the full statement.','cmp-muted'));
      if (current === 'idea') ref('Proof outline',paper.ideaSource);
      if (current === 'question') ref('Context',paper.questionSource);
      ref('Paper PDF',root + id + '.pdf');
    }
    part.append(content,sources);
    return part;
  }
  function renderPair() {
    const aspect = aspects.find(([key]) => key === current)[1];
    get('.cmp-aspects').querySelectorAll('button').forEach(b =>
      b.setAttribute('aria-pressed', String(b.dataset.aspect === current)));
    select.value = current;
    view.setAttribute('aria-label', aspect + ' for both papers');
    view.replaceChildren();
    const edge = related.get(first).find(e => e.id === second);
    if (current === 'summary' && edge) {
      const basis = node('div','','cmp-basis');
      basis.append(edge.url ? link('Shared reference ↗',edge.url) : node('span','Shared topic'),node('p',edge.reason));
      view.append(basis);
    }
    const pair = node('div','','cmp-pair');
    pair.append(column(first,0),column(second,1));
    view.append(pair);
    view.scrollTop = scroll.get(current) || 0;
  }
  function switchAspect(key) {
    if (key === current) return;
    scroll.set(current,view.scrollTop);
    current = key;
    renderPair();
  }

  // Keep the first paper in view while searching. Search and selection are
  // native controls, so keyboard users can also tab directly to any title.
  const normalize = text => text.normalize('NFKD').toLowerCase().replace(/[\u0300-\u036f]/g,'')
    .replace(/(\d)\s*[x×]\s*(?=\d)/g,'$1×').replace(/[\s_.–—-]/g,'');
  const choices = [...byId.values()].map(record => ({
    record, key: normalize([record.title,record.id,style[record.field][0]].join('|'))
  })).sort((a,b) => a.record.title.localeCompare(b.record.title,'en',{numeric:true}));
  function filter() {
    const words = search.value.trim().replace(/(\d)\s*[x×]\s*(?=\d)/gi,'$1×').split(/\s+/).map(normalize);
    const neighbors = new Set(related.get(first).map(x => x.id));
    const groups = [[],[]];
    for (const {record,key} of choices) {
      if (record.id !== first && record.id !== second && words.every(w => key.includes(w)))
        groups[neighbors.has(record.id) ? 0 : 1].push(record);
    }
    const count = groups[0].length+groups[1].length;
    get('.cmp-found').textContent = count ? count + (count === 1 ? ' paper' : ' papers') : 'No matching papers. Try another title or field.';
    view.replaceChildren(titles(byId.get(first),0));
    for (const [index,items] of groups.entries()) {
      if (!items.length) continue;
      view.append(node('h4',index ? 'Other papers' : 'Related papers'));
      for (const r of items) {
        const b = button('',() => setPair(r.id));
        b.className = 'cmp-option';
        b.append(node('span',r.title),node('small',style[r.field][0]));
        view.append(b);
      }
    }
    view.scrollTop = 0;
  }
  search.oninput = filter;
  dialog.addEventListener('keydown', e => {
    // Keep the catalogue shortcuts below the modal inactive.
    e.stopPropagation();
    if (picker.hidden || e.isComposing || e.altKey || e.metaKey || e.ctrlKey) return;
    if (e.target === search) {
      if (e.key === 'Enter' || e.key === 'ArrowDown') {
        e.preventDefault();
        const b = get('.cmp-option');
        if (e.key === 'Enter') b?.click();
        else b?.focus();
      }
    } else if (e.target.matches('.cmp-option') && ['ArrowDown','ArrowUp'].includes(e.key)) {
      e.preventDefault();
      const options = [...view.querySelectorAll('.cmp-option')];
      const i = options.indexOf(e.target) + (e.key === 'ArrowDown' ? 1 : -1);
      if (i < 0) search.focus();
      else options[i]?.focus();
    }
  });
  function choose() {
    if (second) scroll.set(current,view.scrollTop);
    picker.hidden = false;
    share.hidden = change.hidden = controls.hidden = true;
    view.setAttribute('aria-label','Choose a paper to compare');
    search.value = '';
    filter();
    search.focus();
  }
  function setPair(target) {
    clearTimeout(timer);
    share.textContent = 'Copy link';
    if (target !== second) {
      current = 'summary';
      scroll.clear();
    }
    second = target;
    picker.hidden = true;
    share.hidden = change.hidden = controls.hidden = false;
    renderPair();
    change.focus({preventScroll:true});
    onPair(first, second);
  }
  function cancelChooser() {
    if (second) {
      picker.hidden = true;
      share.hidden = change.hidden = controls.hidden = false;
      renderPair();
      change.focus({preventScroll:true});
    } else dialog.close();
  }
  get('.cmp-cancel').onclick = cancelChooser;
  change.onclick = choose;
  close.onclick = () => dialog.close();
  dialog.addEventListener('cancel', e => {
    if (!picker.hidden && second) { e.preventDefault(); cancelChooser(); }
  });
  dialog.addEventListener('click',e => { if (e.target === dialog) dialog.close(); });
  dialog.addEventListener('close', () => {
    if (dialog.open) return;
    clearTimeout(timer);
    share.textContent = 'Copy link';
    view.replaceChildren();
    onClose();
  });
  share.onclick = async () => {
    const href = location.href;
    try {
      await navigator.clipboard.writeText(href);
      clearTimeout(timer);
      share.textContent = 'Copied';
      timer = setTimeout(() => share.textContent = 'Copy link',1700);
    } catch { window.prompt('Copy comparison link',href); }
  };
  function show(a,b) {
    if (!byId.has(a)) return;
    const target = b !== a && byId.has(b) ? b : related.get(a)[0]?.id;
    if (dialog.open && first === a && second === target && picker.hidden) return;
    first = a;
    second = null;
    current = 'summary';
    scroll.clear();
    if (!dialog.open) dialog.showModal();
    if (target) setPair(target);
    else choose();
  }
  return {show,dialog};
}
