// Reklamy (AdSense) i statystyki (Google Analytics 4) dla wszystkich stron pod husk-labs.com.
// Projekty wczytują ten plik z https://husk-labs.com/assets/tag.js, więc identyfikatory zmienia się tylko tutaj.
(() => {
  const ADSENSE = 'ca-pub-4257504702627586';
  const GA4 = 'G-J09J9ESMEC'; // identyfikator pomiaru; puste = statystyki wyłączone
  const BEZ_REKLAM = ['/hp-quiz/', '/MULTIWERSUM-WIKI/'];

  // Lokalny podgląd, testy i kopie offline działają bez Google.
  if (location.hostname !== 'husk-labs.com') return;

  const bezReklam = BEZ_REKLAM.some((p) => location.pathname.startsWith(p));

  // Zgoda na statystyki na stronach bez reklam, gdzie nie ma okienka AdSense.
  // Decyzja jest wspólna dla tych stron i ważna rok. Zmienia ją dowolny przycisk z atrybutem data-ustawienia-statystyk.
  const KLUCZ = 'husk-zgoda-statystyki';
  const ROK = 365 * 864e5;
  const zgoda = () => {
    try { const z = JSON.parse(localStorage.getItem(KLUCZ)); return z && Date.now() - z.czas < ROK ? z.tak === true : null; } catch { return null; }
  };
  const przekazZgode = (tak) => window.gtag('consent', 'update', { analytics_storage: tak ? 'granted' : 'denied' });
  const zapiszZgode = (tak) => {
    try { localStorage.setItem(KLUCZ, JSON.stringify({ tak, czas: Date.now() })); } catch { /* decyzja obowiązuje do zamknięcia strony */ }
    if (bezReklam && window.gtag) przekazZgode(tak);
    if (!tak) {
      for (const c of document.cookie.split('; ')) {
        const nazwa = c.split('=')[0];
        if (/^_ga(_|$)/.test(nazwa)) for (const d of ['', '; domain=.husk-labs.com']) document.cookie = nazwa + '=; path=/; max-age=0' + d;
      }
    }
  };
  let pasek = null;
  const pokazPasek = (powrot) => {
    if (pasek) return;
    const en = document.documentElement.lang.startsWith('en');
    const t = en
      ? { opis: 'Analytics consent', tekst: 'May I count your visit with Google Analytics? If you agree, it will store cookies in your browser.', wiecej: 'Privacy policy', adres: '/en/privacy/', nie: 'No', tak: 'I agree' }
      : { opis: 'Zgoda na statystyki', tekst: 'Czy mogę policzyć Twoją wizytę w Google Analytics? Po zgodzie zapisze on pliki cookie w przeglądarce.', wiecej: 'Polityka prywatności', adres: '/privacy/', nie: 'Nie', tak: 'Zgadzam się' };
    pasek = document.createElement('div');
    // Shadow DOM: style paska i strony nie wpływają na siebie.
    pasek.attachShadow({ mode: 'open' }).innerHTML = `<style>
      section { position: fixed; z-index: 2147483647; left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); max-width: 720px; margin: auto; box-sizing: border-box; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px; padding: 14px 16px; background: #0D1117; color: #fff; border: 1px solid #4B5563; font: 400 15px/1.45 system-ui, sans-serif; text-align: left; }
      p { flex: 1 1 300px; margin: 0; } a { color: #A5B4FC; }
      div { flex: 1 0 220px; display: flex; gap: 10px; }
      button { flex: 1; min-height: 44px; padding: 0 14px; background: #fff; color: #0D1117; border: 0; border-radius: 0; font: 600 15px/1.2 system-ui, sans-serif; cursor: pointer; }
      button:hover { background: #E2E8F0; } :focus-visible { outline: 3px solid #818CF8; outline-offset: 2px; }
    </style><section aria-label="${t.opis}"><p>${t.tekst} <a href="${t.adres}">${t.wiecej}</a></p><div><button type="button" data-z="nie">${t.nie}</button><button type="button" data-z="tak">${t.tak}</button></div></section>`;
    pasek.shadowRoot.addEventListener('click', (e) => {
      const b = e.target.closest('[data-z]');
      if (!b) return;
      zapiszZgode(b.dataset.z === 'tak');
      pasek.remove();
      pasek = null;
      powrot?.focus();
    });
    document.body.append(pasek);
    if (powrot) pasek.shadowRoot.querySelector('button').focus();
  };
  document.addEventListener('click', (e) => {
    const b = e.target.closest?.('[data-ustawienia-statystyk]');
    if (b) pokazPasek(b);
  });

  // Kod gry w adresie quizów jest zarazem kluczem szyfrującym, więc ani on, ani adres
  // poprzedniej strony z kodem nie mogą trafić do Google. Przy okazji gra jest bez reklam.
  const zGry = (adres) => {
    try { const p = new URL(adres).searchParams; return ['host', 'g', 'tv'].some((k) => p.has(k)); } catch { return false; }
  };
  if (zGry(location.href) || zGry(document.referrer)) return;
  // W „Grach w kodach QR” cała gra siedzi w adresie po #.
  if (location.pathname.startsWith('/qr/') && location.hash.length > 1) return;

  const dodaj = (src, cors) => {
    const s = document.createElement('script');
    s.async = true;
    if (cors) s.crossOrigin = 'anonymous';
    s.src = src;
    document.head.append(s);
  };

  // EOG, Wielka Brytania i Szwajcaria: bez zgody nic nie jest zapisywane w przeglądarce.
  // Zgodę zbiera komunikat AdSense („Prywatność i wyświetlanie wiadomości”) i sam ją tu przekazuje,
  // a na stronach bez reklam własny pasek powyżej.
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied',
    wait_for_update: 500,
    region: ['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU',
      'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH'],
  });

  // Strona główna ma kod AdSense wprost w HTML (szuka go tam weryfikacja Google).
  if (!document.documentElement.hasAttribute('data-adsense') && !bezReklam) {
    dodaj('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADSENSE, true);
  }

  if (GA4) {
    if (bezReklam) {
      if (zgoda() !== null) przekazZgode(zgoda());
      else if (document.body) pokazPasek();
      else document.addEventListener('DOMContentLoaded', () => pokazPasek());
    }
    window.gtag('js', new Date());
    window.gtag('config', GA4);
    dodaj('https://www.googletagmanager.com/gtag/js?id=' + GA4);
  }
})();
