// Basic consent mode. The Google tag is absent until the visitor opts in.
(() => {
  const {page, measurementId: id} = document.currentScript.dataset;
  if (!/^G-[A-Z0-9]+$/.test(id) || !page || !/^[a-z0-9-]+$/.test(page)) return;
  const key = 'sota.analytics.v1';
  const origin = 'https://sotaresearch.org';
  const optOut = 'ga-disable-' + id;
  const initiallyDisabled = window[optOut] === true;
  const titles = {home: 'SOTA RESEARCH', catalogue: 'Catalogue', about: 'About',
    invitation: 'Invitation', contact: 'Contact'};
  const isPaper = !Object.hasOwn(titles, page);
  const title = isPaper ? document.querySelector('meta[property="og:title"]')?.content : titles[page];
  const path = isPaper ? '/research/' + page + '/' : page === 'home' ? '/' : '/' + page + '.html';
  const eligible = location.origin === origin && title;
  const noAds = {ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'};
  let loaded = false, active = false, choice = '', storageError = false;

  function blocked() {
    return initiallyDisabled || navigator.globalPrivacyControl || navigator.doNotTrack === '1';
  }

  function referrer() {
    try {
      const url = new URL(document.referrer);
      if (url.protocol === 'https:' || url.protocol === 'http:') return url.protocol + '//' + url.hostname + '/';
    } catch (_) {}
    return '';
  }

  function gtag() { window.dataLayer.push(arguments); }
  function measure() {
    if (!eligible || choice !== 'granted' || active || document.visibilityState !== 'visible') return;
    active = true;
    window[optOut] = false;
    if (!loaded) {
      window.dataLayer = window.dataLayer || [];
      gtag('consent', 'default', {...noAds, analytics_storage: 'denied'});
      gtag('set', 'ads_data_redaction', true);
      gtag('set', 'url_passthrough', false);
    }
    gtag('consent', 'update', {...noAds, analytics_storage: 'granted'});
    if (loaded) return;
    loaded = true;
    // The catalogue keeps searches in the hash and changes its title while reading.
    // Only the generated page key and static metadata define the reported page.
    const view = {page_location: origin + path, page_title: title, page_referrer: referrer()};
    // The Google tag can read document.URL and document.referrer at 'js',
    // before processing 'config'. Set the safe defaults before initialization.
    const privacy = {
      ...view, send_page_view: false, allow_google_signals: false,
      allow_ad_personalization_signals: false, allow_enhanced_conversions: false
    };
    gtag('set', privacy);
    gtag('js', new Date());
    gtag('config', id, {
      ...privacy,
      cookie_domain: 'sotaresearch.org', cookie_flags: 'SameSite=Lax;Secure'
    });
    gtag('event', 'page_view', {...view, send_to: id});
    const tag = document.createElement('script');
    tag.async = true;
    tag.referrerPolicy = 'no-referrer';
    tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    document.head.append(tag);
  }

  function stop() {
    if (location.origin !== origin) return;
    window[optOut] = true;
    if (active) {
      active = false;
      gtag('consent', 'update', {...noAds, analytics_storage: 'denied'});
    }
    // Remove the first-party cookies when a visitor withdraws consent.
    for (const name of ['_ga', '_ga_' + id.slice(2)]) {
      for (const domain of ['', '; Domain=sotaresearch.org']) {
        document.cookie = name + '=; Max-Age=0; Path=/; Secure; SameSite=Lax' + domain;
      }
    }
  }

  const pageRoot = document.querySelector('body > .page') || document.body;
  const settings = document.createElement('button');
  settings.id = 'analytics-settings';
  settings.type = 'button';
  settings.textContent = 'Privacy & cookies';
  settings.setAttribute('aria-controls', 'analytics-prompt');
  settings.setAttribute('aria-haspopup', 'dialog');
  const prompt = document.createElement('dialog');
  prompt.id = 'analytics-prompt';
  prompt.setAttribute('aria-labelledby', 'analytics-title');
  prompt.innerHTML = `
    <div class="privacy-heading">
      <h2 id="analytics-title">Privacy &amp; cookies</h2>
      <button type="button" aria-label="Close" autofocus>×</button>
    </div>
    <p role="status"></p>
    <p>With your permission, Google Analytics uses cookies to count visits. Advertising features are off. Your choice leaves server logs unchanged.</p>
    <div class="privacy-choices">
      <button type="button" value="granted">Allow</button>
      <button type="button" value="denied">Decline</button>
    </div>
    <details>
      <summary>Privacy policy</summary>
      <h3>Hosting logs</h3>
      <p>SOTA RESEARCH uses Firebase Hosting and Google Cloud Logging to count requests for pages and files, diagnose errors and detect unusual traffic. These server logs work without analytics cookies, even if you decline Google Analytics.</p>
      <p>Logs can include the time, IP address, approximate city and country, full requested URL including query parameters, referring URL, browser and device information, response status, size and timing. We keep these request logs for 30 days. Access is restricted to authorised project members.</p>
      <h3>Optional analytics</h3>
      <p>We save your choice in this browser. If you allow Google Analytics 4, Google uses cookies to distinguish visits and receives the page address and title, referring domain and information about your browser and device. We exclude catalogue searches and contact fields from Google Analytics.</p>
      <p>You can choose Decline here at any time to stop Google Analytics and remove its cookies from this browser.</p>
      <h3>Contact</h3>
      <p>When you send a message, your name, email address and message go directly to Google Forms so our team can reply. These fields stay out of our hosting logs. For privacy questions or requests, use ${page === 'contact' ? 'the form on this page' : 'our <a href="/contact.html">contact form</a>'}.</p>
      <a href="https://policies.google.com/technologies/partner-sites"
        target="_blank" rel="noopener noreferrer">How Google uses data ↗</a>
    </details>`;
  const info = prompt.querySelector('[role="status"]');
  const buttons = prompt.querySelector('.privacy-choices');
  pageRoot.append(settings);
  document.body.append(prompt);

  function render() {
    const disabled = blocked();
    info.textContent = disabled ? 'Your browser privacy setting keeps Google Analytics off.' :
      storageError ? 'Google Analytics stays off because this browser cannot save your choice.' :
      choice === 'granted' ? 'Google Analytics is on.' : 'Google Analytics is off.';
    buttons.hidden = !!disabled;
    for (const button of buttons.children) {
      if (choice) button.setAttribute('aria-pressed', String(choice === button.value));
      else button.removeAttribute('aria-pressed');
    }
  }

  function sync() {
    let stored = '';
    try { stored = localStorage.getItem(key); } catch (_) {}
    if (blocked() || storageError) stored = 'denied';
    const previous = choice;
    choice = ['granted', 'denied'].includes(stored) ? stored : '';
    if (choice === 'granted') measure();
    else if (active || previous !== choice) stop();
    render();
  }

  settings.onclick = () => prompt.showModal();
  prompt.querySelector('[aria-label="Close"]').onclick = () => prompt.close();
  prompt.onclose = () => {
    prompt.querySelector('details').open = false;
    prompt.scrollTop = 0;
  };
  buttons.onclick = event => {
    const value = event.target.value;
    if (blocked() || (value !== 'granted' && value !== 'denied')) return;
    try {
      localStorage.setItem(key, value);
      storageError = false;
    } catch (_) {
      storageError = true;
      sync();
      return;
    }
    sync();
    prompt.close();
  };
  // Leave Escape and focus restoration to the native dialog.
  prompt.onkeydown = event => event.stopPropagation();
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) sync();
  });
  window.addEventListener('pageshow', sync);
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') sync();
  });
  sync();
})();
