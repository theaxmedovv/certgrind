// Baholash jadvali: katakcha o'zgarishi bilan saqlanadi, umumiy natijani server hisoblab qaytaradi.
(function () {
  const table = document.querySelector('[data-journal]');
  if (!table) return;
  const status = document.querySelector('[data-status]');
  const csrf = document.querySelector('[name=csrfmiddlewaretoken]').value;
  let queue = Promise.resolve(); // bitta navbat: so'rovlar ketma-ket ketadi (parallel yozishda SQLite qulflanadi, javoblar aralashadi)
  const failed = new Set();
  let pending = 0;

  function paint(el, css) {
    el.classList.remove('is-g', 'is-y', 'is-r');
    if (css) el.classList.add(css);
  }
  const paintSelect = (el) => paint(el, el.selectedOptions[0] && el.selectedOptions[0].dataset.css);

  function report() {
    status.classList.toggle('is-error', failed.size > 0);
    if (failed.size) status.textContent = 'Saqlanmadi! Sahifani yangilab, qayta urinib ko\'ring.';
    else status.textContent = pending ? 'Saqlanmoqda…' : 'Saqlandi ✓';
  }

  async function send(row, el, value) {
    const res = await fetch(table.dataset.saveUrl, {
      method: 'POST',
      keepalive: true,
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrf },
      body: JSON.stringify({ student: Number(row.dataset.student), date: table.dataset.date, field: el.dataset.field, value }),
    });
    const data = await res.json(); // sessiya tugagan bo'lsa login sahifasi keladi va shu yerda xato bo'ladi
    if (!data.ok) throw new Error(data.message);
    const box = row.querySelector('[data-overall]');
    box.textContent = data.overall ? data.overall.label : '—';
    paint(box, data.overall && data.overall.css);
  }

  table.querySelectorAll('select[data-field]').forEach((el) => { el.dataset.saved = el.value; });

  table.addEventListener('change', (e) => {
    const el = e.target.closest('[data-field]');
    if (!el) return;
    const row = el.closest('tr');
    const value = el.value;
    const isSelect = el.tagName === 'SELECT';
    if (isSelect) paintSelect(el);
    pending += 1;
    report();
    queue = queue
      .then(() => send(row, el, value))
      .then(() => {
        el.dataset.saved = value;
        el.classList.remove('is-failed');
        failed.delete(el);
      })
      .catch(() => {
        // tanlov bazaga yozilmadi: ro'yxat oldingi holatiga qaytadi, izoh matni esa o'chirilmaydi
        if (isSelect && el.value === value) { el.value = el.dataset.saved; paintSelect(el); }
        el.classList.add('is-failed');
        failed.add(el);
      })
      .finally(() => { pending -= 1; report(); });
  });

  window.addEventListener('beforeunload', (e) => {
    if (pending) { e.preventDefault(); e.returnValue = ''; }
  });
})();
