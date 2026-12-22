/* Darslar sahifasi: tahrirlanadigan kod kartalari (Python brauzerda, Pyodide + Web Worker orqali;
   Frontend darslarida HTML/CSS natijasi yonida — sandbox iframe'da, skriptlarsiz), «O'zingizni tekshiring»
   savollari, mundarija va o'qish chizig'i. */
(function () {
  const WORKER_URL = '/static/js/py-worker.js?v=2';
  const RUN_LIMIT_MS = 10000;   // bajarilish vaqti chegarasi (Python yuklanish vaqti hisobga kirmaydi)
  const OUT_LIMIT = 40000;      // natija chegarasi (belgi) — zaxira uchun; asosiy cheklov worker'da
  const HINTS = {
    NameError: "Bunday nom topilmadi: o'zgaruvchi yoki funksiya nomi to'g'ri yozilganini tekshiring (katta-kichik harf ham muhim) yoki unga avval qiymat bering.",
    SyntaxError: "Sintaksis xatosi: qavslar, qo'shtirnoqlar va ikki nuqta (:) joyida ekanini tekshiring.",
    IndentationError: "Chekinish xatosi: bitta blokdagi qatorlar bir xil (odatda 4 ta probel) surilgan bo'lishi kerak.",
    TabError: "Tab va probel aralashib ketgan: chekinish uchun faqat probeldan foydalaning.",
    TypeError: "Tur mos emas: masalan, matn (str) bilan sonni (int) qo'shib bo'lmaydi — str() yoki int() bilan o'zgartiring.",
    ValueError: "Qiymat noto'g'ri: masalan, int(\"salom\") — bu matnni songa aylantirib bo'lmaydi.",
    ZeroDivisionError: "Nolga bo'lish mumkin emas.",
    IndexError: "Ro'yxatda bunday indeks yo'q: indekslar 0 dan boshlanadi, oxirgisi len(royxat) - 1.",
    KeyError: "Lug'atda bunday kalit yo'q: kalitni tekshiring yoki .get() metodidan foydalaning.",
    AttributeError: "Bu turdagi qiymatda bunday metod yoki xususiyat yo'q — yozilishini tekshiring.",
    EOFError: "input() uchun qiymat yetmadi: «Kiritiladigan qiymatlar» maydoniga har bir qiymatni alohida qatorga yozing.",
    UnboundLocalError: "Funksiya ichidagi o'zgaruvchiga qiymat berilishidan oldin murojaat qilindi.",
    RecursionError: "Funksiya o'zini o'zi juda ko'p marta chaqirdi.",
  };

  const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  // Til: python/py — Python; html/htm — HTML (ichidagi <style> ham), faqat CSS bo'lsa — CSS; css — CSS
  const HL_LANG = { python: 'python', py: 'python', html: 'xml', htm: 'xml', css: 'css' };
  const LANG_NAMES = { python: 'Python', py: 'Python', html: 'HTML', htm: 'HTML', css: 'CSS' };
  const highlight = (src, lang) => {
    if (!window.hljs) return esc(src);
    let language = HL_LANG[lang] || 'python';
    if (language === 'xml' && src.trim() && !/^\s*</.test(src)) language = 'css';
    return hljs.highlight(src, { language, ignoreIllegals: true }).value;
  };
  const lineNums = (src) => src.split('\n').map((_, i) => i + 1).join('\n');
  const button = (icon, label, cls) => {
    const b = el('button', 'code-btn ' + (cls || ''), `<i data-lucide="${icon}"></i><span>${label}</span>`);
    b.type = 'button';
    return b;
  };
  const setLabel = (b, icon, label) => { b.innerHTML = `<i data-lucide="${icon}"></i><span>${label}</span>`; };

  // =============================================================== Python ishga tushiruvchi
  let worker = null, workerReady = false, active = null, seq = 0;

  function spawn() {
    worker = new Worker(WORKER_URL);
    workerReady = false;
    worker.onmessage = (e) => onMessage(e.data || {});
    worker.onerror = (e) => { e.preventDefault(); fail("Python yuklanmadi. Internet aloqasini tekshirib, qayta urinib ko'ring."); };
  }

  function kill() {
    if (worker) worker.terminate();
    worker = null; workerReady = false;
  }

  function onMessage(m) {
    if (m.type === 'ready') { workerReady = true; return; }
    if (m.type === 'fatal') { fail("Python yuklanmadi: " + m.text); return; }
    if (!active || (m.id && m.id !== active.id)) return;
    if (m.type === 'started') {
      active.card.status('Bajarilmoqda…');
      active.timer = setTimeout(() => stop(true), RUN_LIMIT_MS);
    } else if (m.type === 'out' || m.type === 'err') {
      write(m.text, m.type === 'err');
    } else if (m.type === 'done') {
      finish(m.ms);
    }
  }

  function write(text, isErr) {
    if (!text || active.size > OUT_LIMIT) return;
    active.size += text.length;
    if (active.size > OUT_LIMIT) text = text.slice(0, Math.max(0, text.length - (active.size - OUT_LIMIT))) + "\n… (natija juda uzun — qisqartirildi)\n";
    if (isErr) active.err += text;
    active.card.print(text, isErr);
  }

  function release() {
    if (!active) return;
    clearTimeout(active.timer);
    setLabel(active.card.runBtn, 'play', 'Ishga tushirish');
    active = null;
    document.querySelectorAll('.code-btn.run').forEach((b) => (b.disabled = false));
  }

  function finish(ms) {
    const card = active.card;
    if (!card.hasOutput()) card.note('(dastur hech narsa chiqarmadi)');
    const lines = active.err.trim().split('\n');
    const name = (lines[lines.length - 1].match(/^(\w+)(?::|$)/) || [])[1];
    if (active.err && HINTS[name]) card.hint('💡 ' + HINTS[name]);
    card.status(active.err ? 'Xato bilan tugadi' : `Bajarildi · ${ms} ms`);
    release();
  }

  function stop(byTimeout) {
    if (!active) return;
    const card = active.card;
    kill();
    card.hint(byTimeout
      ? "⏱ Dastur " + RUN_LIMIT_MS / 1000 + " soniyadan ko'p ishladi va to'xtatildi. Cheksiz tsikl yo'qmi? (while ichida shart o'zgaryaptimi yoki break bormi?)"
      : "⏹ Dastur to'xtatildi.");
    card.status("To'xtatildi");
    release();
  }

  function fail(msg) {
    kill();
    if (!active) return;
    active.card.print(msg + '\n', true);
    active.card.status('Xato');
    release();
  }

  function run(card) {
    if (active) { if (active.card === card) stop(false); return; }
    let stdin = [];
    if (card.needsInput()) {
      stdin = card.stdinBox.value.replace(/\r/g, '').split('\n');
      if (stdin.length && stdin[stdin.length - 1] === '') stdin.pop();
    }
    active = { card, id: ++seq, timer: null, size: 0, err: '' };
    document.querySelectorAll('.code-btn.run').forEach((b) => (b.disabled = b !== card.runBtn));
    setLabel(card.runBtn, 'square', "To'xtatish");
    card.reset();
    if (!worker) spawn();
    card.status(workerReady ? 'Bajarilmoqda…' : "Python yuklanmoqda… (birinchi marta bir necha soniya)");
    worker.postMessage({ type: 'run', id: active.id, code: card.value(), stdin });
  }

  // =============================================================== kod kartasi
  function buildCard(pre, code, runnable, lang = 'python') {
    const src = code.textContent.replace(/\n$/, '');
    const card = el('div', 'code-card');
    const bar = el('div', 'code-bar', `<span class="lang"><i data-lucide="${runnable ? 'square-terminal' : 'file-code-2'}"></i>${LANG_NAMES[lang] || 'Python'}</span>`);
    const edit = el('div', 'code-edit' + (runnable ? '' : ' readonly'));
    const nums = el('div', 'nums');
    const area = el('div', 'area');
    const shown = el('pre');
    const shownCode = el('code');
    shown.appendChild(shownCode);
    area.appendChild(shown);
    edit.append(nums, area);
    card.append(bar, edit);
    const paint = (text) => {
      shownCode.innerHTML = highlight(text, lang) + (text.endsWith('\n') ? ' ' : '');
      nums.textContent = lineNums(text);
    };
    paint(src);

    const api = { value: () => src };
    const copyBtn = button('copy', 'Nusxa', 'hide-sm');
    copyBtn.title = 'Kodni nusxalash';
    copyBtn.onclick = async () => {
      try { await navigator.clipboard.writeText(api.value()); setLabel(copyBtn, 'check', 'Nusxalandi'); }
      catch (_) { setLabel(copyBtn, 'x', 'Bo\'lmadi'); }
      setTimeout(() => setLabel(copyBtn, 'copy', 'Nusxa'), 1500);
    };
    bar.appendChild(copyBtn);
    if (!runnable) { pre.replaceWith(card); return null; }

    const ta = el('textarea');
    ta.value = src;
    ta.spellcheck = false;
    ta.setAttribute('autocapitalize', 'off');
    ta.setAttribute('autocomplete', 'off');
    ta.setAttribute('autocorrect', 'off');
    ta.setAttribute('aria-label', "Python kodi — o'zgartirib, ishga tushirishingiz mumkin (Ctrl+Enter)");
    area.appendChild(ta);

    const resetBtn = button('rotate-ccw', 'Asli', 'hide-sm');
    resetBtn.title = 'Kodni asl holiga qaytarish';
    resetBtn.hidden = true;
    const runBtn = button('play', 'Ishga tushirish', 'run');
    runBtn.title = 'Ishga tushirish (Ctrl+Enter)';
    bar.append(resetBtn, runBtn);

    const stdinWrap = el('div', 'code-stdin', '<label>Kiritiladigan qiymatlar — input() uchun, har biri alohida qatorda</label>');
    const stdinBox = el('textarea');
    stdinBox.rows = 2;
    stdinBox.spellcheck = false;
    stdinBox.setAttribute('aria-label', 'input() uchun qiymatlar');
    stdinWrap.appendChild(stdinBox);
    const out = el('div', 'code-out');
    const head = el('div', 'head', '<i data-lucide="terminal" class="w-3.5 h-3.5"></i>Natija<span class="t"></span>');
    const outPre = el('pre');
    out.append(head, outPre);
    out.hidden = true;
    card.append(stdinWrap, out);

    const needsInput = () => /\binput\s*\(/.test(ta.value);
    const sync = () => {
      paint(ta.value);
      ta.scrollTop = 0; ta.scrollLeft = 0;
      resetBtn.hidden = ta.value === src;
      stdinWrap.hidden = !needsInput();
    };
    sync();
    ta.addEventListener('input', sync);
    ta.addEventListener('keydown', (e) => onKey(e, ta, () => run(cardApi)));
    resetBtn.onclick = () => { ta.value = src; sync(); };
    runBtn.onclick = () => run(cardApi);

    const cardApi = {
      runBtn, stdinBox, needsInput,
      value: () => ta.value,
      setStdin: (text) => { stdinBox.value = text; stdinBox.rows = Math.min(6, Math.max(2, text.split('\n').length)); },
      reset: () => { out.hidden = false; outPre.innerHTML = ''; head.querySelector('.t').textContent = ''; },
      print: (text, isErr) => {
        if (isErr) outPre.appendChild(el('span', 'err')).textContent = text;
        else outPre.appendChild(document.createTextNode(text));
        outPre.scrollTop = outPre.scrollHeight;
      },
      note: (text) => { outPre.appendChild(el('span', 'note')).textContent = text; },
      hint: (text) => { outPre.appendChild(el('span', 'hint')).textContent = text; },
      hasOutput: () => outPre.textContent.length > 0,
      status: (text) => { head.querySelector('.t').textContent = text; },
    };
    api.value = cardApi.value;
    pre.replaceWith(card);
    return cardApi;
  }

  // =============================================================== HTML/CSS: jonli natija (Frontend darslari)
  // Natija sandbox iframe'da: skriptlar o'chiq; allow-same-origin — sahifa iframe balandligini o'lchashi va havolalar
  // hamda formalarni ushlab qolishi uchun (skriptsiz bu xavfsiz); allow-forms — required kabi tekshiruvlar ishlashi uchun.
  const PREVIEW = { min: 64, max: 460, phone: 375, delay: 350 };
  const SANDBOX = 'allow-same-origin allow-forms allow-popups allow-popups-to-escape-sandbox';
  const VOID = /^(area|base|br|col|embed|hr|img|input|link|meta|source|track|wbr)$/i;
  const lazy = 'IntersectionObserver' in window
    ? new IntersectionObserver((items) => items.forEach((x) => { if (x.isIntersecting) { lazy.unobserve(x.target); x.target._show(); } }), { rootMargin: '300px' })
    : null;

  function buildLiveCard(pre, code) {
    const src = code.textContent.replace(/\n$/, '');
    const card = el('div', 'code-card web-card');
    const bar = el('div', 'code-bar', '<span class="lang"><i data-lucide="code-xml"></i>HTML</span>');
    const edit = el('div', 'code-edit');
    const nums = el('div', 'nums');
    const area = el('div', 'area');
    const shown = el('pre');
    const shownCode = el('code');
    shown.appendChild(shownCode);
    const ta = el('textarea');
    ta.value = src;
    ta.spellcheck = false;
    ['autocapitalize', 'autocomplete', 'autocorrect'].forEach((a) => ta.setAttribute(a, 'off'));
    ta.setAttribute('aria-label', "HTML va CSS kodi — o'zgartiring, natija pastda darhol yangilanadi");
    area.append(shown, ta);
    edit.append(nums, area);

    const copyBtn = button('copy', 'Nusxa', 'hide-sm');
    copyBtn.title = 'Kodni nusxalash';
    copyBtn.onclick = async () => {
      try { await navigator.clipboard.writeText(ta.value); setLabel(copyBtn, 'check', 'Nusxalandi'); }
      catch (_) { setLabel(copyBtn, 'x', 'Bo\'lmadi'); }
      setTimeout(() => setLabel(copyBtn, 'copy', 'Nusxa'), 1500);
    };
    const resetBtn = button('rotate-ccw', 'Asli');
    resetBtn.title = 'Kodni asl holiga qaytarish';
    resetBtn.hidden = true;
    bar.append(copyBtn, resetBtn);

    // natija oynasi: brauzer oynasiga o'xshash ramka, kenglikni almashtirish (to'liq / telefon)
    const view = el('div', 'web-view');
    const head = el('div', 'web-head', '<span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="ttl">Natija</span>');
    const sizes = el('div', 'web-sizes');
    const sizeBtn = (icon, label, phone) => {
      const b = el('button', phone ? '' : 'on', `<i data-lucide="${icon}"></i><span>${label}</span>`);
      b.type = 'button';
      b.title = phone ? `Telefon ekrani (${PREVIEW.phone}px)` : "To'liq kenglik";
      b.onclick = () => { sizes.querySelectorAll('button').forEach((x) => x.classList.toggle('on', x === b)); frameWrap.classList.toggle('phone', phone); fit(); };
      return b;
    };
    sizes.append(sizeBtn('monitor', "To'liq", false), sizeBtn('smartphone', 'Telefon', true));
    head.appendChild(sizes);
    const frameWrap = el('div', 'web-frame-wrap');
    const frame = el('iframe', 'web-frame');
    frame.setAttribute('sandbox', SANDBOX);
    frame.setAttribute('title', 'Kod natijasi');
    frame.style.height = PREVIEW.min + 'px';
    frameWrap.appendChild(frame);
    const note = el('div', 'web-note');
    note.hidden = true;
    view.append(head, frameWrap, note);
    card.append(bar, edit, view);

    function fit() {
      const doc = frame.contentDocument;
      if (!doc || !doc.documentElement) return;
      frame.style.height = PREVIEW.min + 'px';
      const h = Math.max(doc.documentElement.scrollHeight, doc.body ? doc.body.scrollHeight : 0);
      frame.style.height = Math.min(PREVIEW.max, Math.max(PREVIEW.min, h)) + 'px';
    }
    function wire() {
      const doc = frame.contentDocument;
      if (!doc) return;
      // «#bo'lim» havolalari natija ichida aylantiradi, boshqa havolalar yangi oynada ochiladi (dars sahifasi o'rniga)
      doc.addEventListener('click', (e) => {
        const a = e.target.closest && e.target.closest('a[href]');
        if (!a) return;
        e.preventDefault();
        const href = a.getAttribute('href');
        if (href.startsWith('#')) {
          const target = href.length > 1 ? doc.getElementById(decodeURIComponent(href.slice(1))) : doc.documentElement;
          if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else if (/^https?:/i.test(href)) {
          window.open(a.href, '_blank', 'noopener');
        } else if (/^(mailto|tel):/i.test(href)) {
          showNote(`${/^mailto:/i.test(href) ? '✉️ Pochta' : '📞 Qo\'ng\'iroq'} havolasi: ${href} — telefonda yoki kompyuterda tegishli dastur ochiladi.`);
        } else {
          showNote(`🔗 Havola bosildi: ${href} — o'z kompyuteringizda bu fayl ochiladi.`);
        }
      });
      // forma yuborilmaydi: o'rniga qanday ma'lumot ketishi ko'rsatiladi
      doc.addEventListener('submit', (e) => {
        e.preventDefault();
        const form = e.target;
        const pairs = [...new FormData(form, e.submitter || undefined).entries()]
          .map(([k, v]) => `${k} = ${v instanceof File ? (v.name || "(fayl tanlanmagan)") : v || '(bo\'sh)'}`);
        const method = (form.getAttribute('method') || 'get').toUpperCase();
        showNote(`📨 Forma yuborildi (${method}${form.getAttribute('action') ? ' → ' + form.getAttribute('action') : ''}):\n` +
                 (pairs.length ? pairs.join('\n') : "(name atributi bor maydon yo'q — hech narsa yuborilmadi)"));
      });
      if (window.ResizeObserver && doc.body) new ResizeObserver(() => fit()).observe(doc.body);
      fit();
    }
    function showNote(text) { note.textContent = text; note.hidden = false; }
    frame.addEventListener('load', wire);

    let timer = null, shownOnce = false;
    const render = () => { note.hidden = true; frame.srcdoc = ta.value; };
    const paint = () => {
      shownCode.innerHTML = highlight(ta.value, 'html') + (ta.value.endsWith('\n') ? ' ' : '');
      nums.textContent = lineNums(ta.value);
      resetBtn.hidden = ta.value === src;
    };
    paint();
    ta.addEventListener('input', () => {
      paint();
      ta.scrollTop = 0; ta.scrollLeft = 0;
      clearTimeout(timer);
      if (shownOnce) timer = setTimeout(render, PREVIEW.delay);
    });
    ta.addEventListener('keydown', (e) => onKey(e, ta, () => { clearTimeout(timer); render(); }, 'web'));
    resetBtn.onclick = () => { ta.value = src; paint(); render(); };
    frame._fit = fit;
    card._show = () => { if (!shownOnce) { shownOnce = true; render(); } };
    pre.replaceWith(card);
    if (lazy) lazy.observe(card); else card._show();
    return null;
  }

  // Yopiq «Yechimni ko'rish» ochilganda ichidagi natija balandligi qayta o'lchanadi
  document.addEventListener('toggle', (e) => {
    if (e.target.open) e.target.querySelectorAll('iframe.web-frame').forEach((f) => f._fit && f._fit());
  }, true);
  addEventListener('resize', () => document.querySelectorAll('iframe.web-frame').forEach((f) => f._fit && f._fit()));

  // Tab -> 4 probel (HTML/CSS: 2), Enter -> chekinishni saqlash (Python: ":" dan keyin +4; HTML/CSS: ochiluvchi teg
  // yoki «{» dan keyin +2), Ctrl/Cmd+Enter -> ishga tushirish, Esc -> Tab bilan chiqish
  function onKey(e, ta, runNow, mode) {
    const web = mode === 'web';
    const unit = web ? '  ' : '    ';
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); runNow(); return; }
    if (e.key === 'Escape') { ta.dataset.escaped = '1'; return; }
    const insert = (text) => {
      if (!document.execCommand('insertText', false, text)) ta.setRangeText(text, ta.selectionStart, ta.selectionEnd, 'end');
      ta.dispatchEvent(new Event('input'));
    };
    if (e.key === 'Tab' && !e.shiftKey && !ta.dataset.escaped) { e.preventDefault(); insert(unit); return; }
    delete ta.dataset.escaped;
    if (e.key === 'Enter' && !e.shiftKey) {
      const before = ta.value.slice(0, ta.selectionStart);
      const line = before.slice(before.lastIndexOf('\n') + 1);
      let indent = (line.match(/^[ ]*/) || [''])[0];
      if (web) {
        const open = line.match(/<([a-z][\w-]*)(?:\s[^<>]*)?>\s*$/i);
        if (/\{\s*$/.test(line) || (open && !VOID.test(open[1]) && !new RegExp(`</${open[1]}>`, 'i').test(line))) indent += unit;
      } else if (/:\s*$/.test(line)) indent += unit;
      e.preventDefault();
      insert('\n' + indent);
    }
  }

  function staticHighlight(pre, code) {
    const lang = ((code.className || '').match(/language-([\w-]+)/) || [])[1];
    if (window.hljs && code) code.innerHTML = highlight(code.textContent.replace(/\n$/, ''), lang);
  }

  function enhanceCode(root) {
    let last = null;
    root.querySelectorAll('pre > code').forEach((code) => {
      const pre = code.parentElement;
      const lang = ((code.className || '').match(/language-([\w-]+)/) || [])[1] || '';
      if (pre.closest('.quiz')) { staticHighlight(pre, code); return; }
      if (lang === 'output') { pre.classList.add('out-block'); last = null; return; }
      if (lang === 'stdin') { if (last) last.setStdin(code.textContent.replace(/\n$/, '')); pre.remove(); return; }
      if (lang === 'python' || lang === 'py') { last = buildCard(pre, code, lang === 'python'); return; }
      if (lang === 'html') { last = buildLiveCard(pre, code); return; }
      if (lang === 'htm' || lang === 'css') { last = buildCard(pre, code, false, lang); return; }
      pre.classList.add('plain-block');
      last = null;
    });
  }

  // =============================================================== test savollari
  function initQuiz(quiz) {
    const questions = [...quiz.querySelectorAll('.quiz-q')];
    const score = quiz.querySelector('[data-quiz-score]');
    const en = quiz.closest('[lang="en"]') !== null;          // PCEP darsligining inglizcha matni
    quiz.addEventListener('click', (e) => {
      const opt = e.target.closest('.quiz-opt');
      if (!opt || opt.disabled) return;
      const q = opt.closest('.quiz-q');
      if (q.dataset.done) return;
      const ok = opt.dataset.ok === '1';
      q.dataset.done = ok ? 'right' : 'wrong';
      q.querySelectorAll('.quiz-opt').forEach((b) => { b.disabled = true; if (b.dataset.ok === '1') b.classList.add('is-right'); });
      if (!ok) opt.classList.add('is-wrong');
      const why = q.querySelector('.quiz-why');
      const verdict = en ? (ok ? 'Correct! 🎉' : 'Not quite. The correct answer is shown in green.')
                         : (ok ? "To'g'ri! 🎉" : "Afsuski, xato. To'g'ri javob yashil rangda.");
      why.insertAdjacentHTML('afterbegin', `<span class="verdict ${ok ? 'ok' : 'no'}">${verdict}</span>`);
      why.hidden = false;
      if (window.Sfx) { Sfx.unlock(); Sfx.play(ok ? 'correct' : 'wrong'); }
      const done = questions.filter((x) => x.dataset.done).length;
      const right = questions.filter((x) => x.dataset.done === 'right').length;
      const best = right === questions.length;
      score.textContent = en
        ? (done < questions.length ? `${done}/${questions.length} answered · ${right} correct`
                                   : `Score: ${right}/${questions.length}${best ? ' — excellent! 🏆' : ''}`)
        : (done < questions.length ? `${done}/${questions.length} ta javob · ${right} tasi to'g'ri`
                                   : `Natija: ${right}/${questions.length} to'g'ri${best ? ' — a\'lo! 🏆' : ''}`);
      if (done === questions.length) {
        score.classList.toggle('all-right', right === questions.length);
        if (right === questions.length && window.FX) FX.confetti(false);
      }
      document.dispatchEvent(new CustomEvent('lesson:quiz'));
    });
  }

  function quizTotals() {
    const all = document.querySelectorAll('.lesson-body .quiz-q');
    return { total: all.length, right: document.querySelectorAll('.lesson-body .quiz-q[data-done="right"]').length,
             done: document.querySelectorAll('.lesson-body .quiz-q[data-done]').length };
  }

  // =============================================================== mundarija va o'qish chizig'i
  function initToc(body) {
    const links = new Map([...document.querySelectorAll('.lesson-toc a[href^="#"]')].map((a) => [a.getAttribute('href').slice(1), a]));
    if (!links.size) return;
    const heads = [...body.querySelectorAll('h2[id]')].filter((h) => links.has(h.id));
    // Havola bosilganda sarlavha shu chiziqqa tushadi (html scroll-padding + sarlavha scroll-margin) — undan biroz pastgacha «joriy»
    const px = (el, prop) => parseFloat(getComputedStyle(el)[prop]) || 0;
    const line = px(document.documentElement, 'scrollPaddingTop') + (heads[0] ? px(heads[0], 'scrollMarginTop') : 0) + 48;
    let queued = false;
    const update = () => {
      queued = false;
      let current = null;
      for (const h of heads) if (h.getBoundingClientRect().top < line) current = h;
      if (heads.length && innerHeight + scrollY >= document.documentElement.scrollHeight - 4) current = heads[heads.length - 1];
      links.forEach((a, id) => a.classList.toggle('is-active', !!current && current.id === id));
    };
    addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  function initProgressBar(body) {
    const bar = document.querySelector('.read-progress');
    if (!bar) return;
    const update = () => {
      const r = body.getBoundingClientRect();
      const total = r.height - innerHeight * 0.6;
      const p = total > 0 ? Math.min(1, Math.max(0, -r.top / total)) : 1;
      bar.style.transform = `scaleX(${p})`;
    };
    addEventListener('scroll', update, { passive: true });
    addEventListener('resize', update);
    update();
  }

  // =============================================================== ishga tushirish
  const body = document.querySelector('.lesson-body');
  if (!body) return;
  enhanceCode(body);
  body.querySelectorAll('[data-quiz]').forEach(initQuiz);
  initToc(body);
  initProgressBar(body);

  const form = document.querySelector('[data-complete-form]');
  const label = document.querySelector('[data-lesson-quiz]');
  const refresh = () => {
    const t = quizTotals();
    if (form) form.querySelector('[name="quiz_correct"]').value = t.right;
    if (label && t.total) label.textContent = t.done ? `Test: ${t.right}/${t.total} to'g'ri` : `Test: ${t.total} ta savol — hali yechilmagan`;
  };
  document.addEventListener('lesson:quiz', refresh);
  refresh();
})();
