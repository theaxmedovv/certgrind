// Mashq testi (o'quvchi yolg'iz yechadi). To'g'ri javoblar serverdan faqat javob berilgandan keyin (o'rganish rejimida) keladi.
function practicePlay() {
  const SHAPES = ['▲', '◆', '●', '■', '★', '⬢'];
  const D = JSON.parse(document.getElementById('practice-data').textContent);
  return {
    SHAPES,
    id: D.id, learning: D.learning_mode, items: D.questions, remaining: D.remaining,
    idx: 0, busy: false, error: '', codeLines: [], _t: null, finishing: false,
    get cur() { return this.items[this.idx] || null; },
    get answeredCount() { return this.items.filter((q) => q.answered).length; },
    csrf() { return document.querySelector('[name=csrfmiddlewaretoken]').value; },
    fmt(s) { s = Math.max(0, s || 0); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); },
    init() {
      // sahifa qayta ochilsa: birinchi javobsiz savoldan davom etadi
      const first = this.items.findIndex((q) => !q.answered);
      this.idx = first === -1 ? this.items.length - 1 : first;
      this.show();
      if (this.remaining !== null) {
        this._t = setInterval(() => {
          this.remaining -= 1;
          if (this.remaining <= 0) { clearInterval(this._t); this.finish(); }
        }, 1000);
      }
    },
    show() { this.codeLines = highlightCode(this.cur ? this.cur.code : ''); this.error = ''; },
    optClass(o) {
      const q = this.cur;
      if (!q || !q.answered) return '';
      if (!this.learning) return q.selected.includes(o.id) ? 'chosen' : 'dim';
      if (q.correct_ids && q.correct_ids.includes(o.id)) return 'chosen';
      return 'dim';
    },
    async post(path, body) {
      const r = await fetch('/mashq/' + this.id + '/' + path + '/', {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'X-CSRFToken': this.csrf() }, body: JSON.stringify(body || {}),
      });
      return { status: r.status, data: await r.json() };
    },
    async choose(o) {
      const q = this.cur;
      if (!q || q.answered || this.busy) return;
      this.busy = true; this.error = '';
      try {
        const { data } = await this.post('javob', { answer: q.id, option: o.id });
        if (data.ok) {
          q.answered = true; q.selected = [o.id];
          if (this.learning) { q.is_correct = data.is_correct; q.correct_ids = data.correct_ids; }
          else setTimeout(() => this.next(), 250);
        } else if (data.code === 'timeout' || data.code === 'finished') {
          return this.finish();
        } else if (data.code === 'answered') {
          q.answered = true;
        } else this.error = data.message || 'Xatolik';
      } catch (e) { this.error = "Aloqa xatosi, qayta urinib ko'r 🙂"; }
      this.busy = false;
    },
    next() {
      if (this.idx + 1 >= this.items.length) return this.finish();
      this.idx += 1; this.show(); window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    confirmFinish() {
      const left = this.items.length - this.answeredCount;
      if (!left || confirm(left + " ta savolga javob bermading. Baribir yakunlaymizmi?")) this.finish();
    },
    async finish() {
      if (this.finishing) return;
      this.finishing = true; clearInterval(this._t);
      try { const { data } = await this.post('yakunlash'); location.href = data.url; }
      catch (e) { this.finishing = false; this.error = "Aloqa xatosi, qayta urinib ko'r 🙂"; }
    },
  };
}
