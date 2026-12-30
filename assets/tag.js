// Reklamy (AdSense) i statystyki (Google Analytics 4) dla wszystkich stron pod husk-labs.com.
// Projekty wczytują ten plik z https://husk-labs.com/assets/tag.js, więc identyfikatory zmienia się tylko tutaj.
(() => {
  const ADSENSE = 'ca-pub-4257504702627586';
  const GA4 = 'G-J09J9ESMEC'; // identyfikator pomiaru; puste = statystyki wyłączone
  const BEZ_REKLAM = ['/hp-quiz/', '/MULTIWERSUM-WIKI/'];

  // Lokalny podgląd, testy i kopie offline działają bez Google.
  if (location.hostname !== 'husk-labs.com') return;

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
  // Zgodę zbiera komunikat AdSense („Prywatność i wyświetlanie wiadomości”) i sam ją tu przekazuje.
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied',
    wait_for_update: 500,
    region: ['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU',
      'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH'],
  });

  // Strona główna ma kod AdSense wprost w HTML (szuka go tam weryfikacja Google).
  if (!document.documentElement.hasAttribute('data-adsense') && !BEZ_REKLAM.some((p) => location.pathname.startsWith(p))) {
    dodaj('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADSENSE, true);
  }

  if (GA4) {
    window.gtag('js', new Date());
    window.gtag('config', GA4);
    dodaj('https://www.googletagmanager.com/gtag/js?id=' + GA4);
  }
})();
