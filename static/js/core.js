// Umumiy yordamchilar: mavzu (tungi rejim), o'quvchi ikonkasi, count-up, Lottie, ikonkalar
(function () {
  const REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  window.REDUCED = REDUCED;

  // ---------- tungi rejim (o'qituvchi paneli)
  window.Theme = {
    isDark() { return document.documentElement.classList.contains('dark'); },
    toggle() {
      const d = !this.isDark();
      document.documentElement.classList.toggle('dark', d);
      try { localStorage.setItem('theme', d ? 'dark' : 'light'); } catch (_) {}
      document.dispatchEvent(new CustomEvent('themechange'));
    },
  };

  // ---------- o'quvchi ikonkasi: standart odam ikonkasi, foni o'quvchi ID si asosida (serverdan `color` keladi)
  window.UserIcon = {
    svg(color, cls) {
      const c = /^#[0-9a-fA-F]{6}$/.test(color || '') ? color : '#6C3BFF';
      return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" class="${cls || 'w-full h-full'}" aria-hidden="true">` +
        `<circle cx="32" cy="32" r="32" fill="${c}"/>` +
        `<circle cx="32" cy="24" r="11" fill="#fff"/>` +
        `<path d="M10 58c1.5-12 11-20 22-20s20.5 8 22 20a31 31 0 0 1-44 0Z" fill="#fff"/></svg>`;
    },
  };

  // ---------- Alpine direktivalari
  document.addEventListener('alpine:init', () => {
    // x-usericon="rang": standart odam ikonkasini (berilgan fonda) element ichiga qo'yadi
    Alpine.directive('usericon', (el, { expression }, { effect, evaluateLater }) => {
      const get = evaluateLater(expression);
      effect(() => get((v) => { el.innerHTML = UserIcon.svg(v); }));
    });
    // x-countup="son": raqam o'zgarganda sanab o'sadi/kamayadi
    Alpine.directive('countup', (el, { expression }, { effect, evaluateLater }) => {
      const get = evaluateLater(expression);
      const state = { v: 0 };
      effect(() => get((to) => {
        to = Number(to) || 0;
        if (REDUCED || !window.gsap) { state.v = to; el.textContent = Math.round(to); return; }
        gsap.to(state, { v: to, duration: .9, ease: 'power2.out', onUpdate: () => (el.textContent = Math.round(state.v)) });
      }));
    });
  });

  // ---------- Lottie (ixtiyoriy): /static/lottie/<nom>.json bo'lsa o'ynaydi, bo'lmasa CSS effekt ishlaydi
  window.Lottie = {
    async play(el, name) {
      if (!window.lottie || !el || REDUCED) return false;
      try {
        const r = await fetch(`/static/lottie/${name}.json`, { method: 'HEAD' });
        if (!r.ok) return false;
        lottie.loadAnimation({ container: el, path: `/static/lottie/${name}.json`, loop: false, autoplay: true });
        return true;
      } catch (_) { return false; }
    },
  };

  window.FACTS = [
    'Bilasanmi? Tez javob ko\'proq ball beradi ⚡',
    'Ketma-ket 3 ta to\'g\'ri javob — maxfiy kod beradi 🎁',
    'Maxfiy kod bilan raqibingni muzlatishing yoki ball o\'g\'irlashing mumkin ❄️💰',
    'Testda boshqa oynaga o\'tma — darhol chetlatilasan 🔒',
    'Klaviaturada 1, 2, 3, 4 tugmalari bilan ham javob berish mumkin ⌨️',
    'Xato qilsang — ham hechqisi yo\'q, keyingi savol seniki! 💪',
    'Oxirgi 10 soniyada taymer qizarib pulsatsiya qiladi ⏱️',
  ];

  // ---------- Lucide ikonkalari
  function icons() { if (window.lucide) lucide.createIcons(); }
  document.addEventListener('DOMContentLoaded', () => {
    icons();
    let t;
    new MutationObserver(() => { clearTimeout(t); t = setTimeout(icons, 60); }).observe(document.body, { childList: true, subtree: true });
  });
})();
