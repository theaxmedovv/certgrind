/* Darslar uchun Python ishga tushiruvchi: Web Worker + Pyodide.
   Kod o'quvchining brauzerida bajariladi — serverga yuborilmaydi. Cheksiz tsikl bo'lsa,
   asosiy sahifa (lessons.js) bu worker'ni to'xtatib (terminate), yangisini yaratadi. */
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.29.3/full/";
importScripts(PYODIDE_URL + "pyodide.js");

const RUNNER = `
import builtins, linecache, sys, traceback

def __bilimdon_run(src, feed):
    feed = list(feed)
    def _input(prompt=""):
        sys.stdout.write(str(prompt))
        if not feed:
            raise EOFError("input() uchun qiymat qolmadi")
        value = feed.pop(0)
        sys.stdout.write(value + "\\n")
        return value
    builtins.input = _input
    linecache.cache["<kod>"] = (len(src), None, src.splitlines(True), "<kod>")
    scope = {"__name__": "__main__", "__builtins__": builtins}
    try:
        exec(compile(src, "<kod>", "exec"), scope)
    except SystemExit:
        pass
    except BaseException as e:
        tb = e.__traceback__.tb_next if e.__traceback__ else None   # ichki (ishga tushiruvchi) qatorni ko'rsatmaymiz
        sys.stderr.write("".join(traceback.format_exception(type(e), e, tb)))
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
`;

// Natija bo'laklab yuboriladi: har bir print uchun alohida xabar yuborilsa, cheksiz tsiklda
// asosiy sahifa xabarlar oqimidan qotib qoladi va «To'xtatish» tugmasi ham ishlamaydi.
const FLUSH_MS = 80;
const CAP = { out: 20000, err: 8000 };   // shundan ortig'i yuborilmaydi (dastur esa vaqt chegarasigacha ishlayveradi)
let runId = 0, pend = "", pendKind = "out", last = 0, used = { out: 0, err: 0 }, cut = { out: false, err: false };

function flush() {
  if (pend) postMessage({ type: pendKind, id: runId, text: pend });
  pend = "";
  last = performance.now();
}

function emit(kind, text) {
  if (!text || cut[kind]) return;
  if (kind !== pendKind && pend) flush();
  pendKind = kind;
  const room = CAP[kind] - used[kind];
  if (text.length > room) {
    text = text.slice(0, room) + "\n… (natija juda uzun — qolgani ko'rsatilmadi)\n";
    cut[kind] = true;
  }
  used[kind] += text.length;
  pend += text;
  if (cut[kind] || performance.now() - last >= FLUSH_MS) flush();
}

let pyodide = null;
const ready = (async () => {
  pyodide = await loadPyodide({ indexURL: PYODIDE_URL });
  const outDec = new TextDecoder(), errDec = new TextDecoder();   // stream: ko'p baytli harflar bo'linib qolmasin
  pyodide.setStdout({ write: (buf) => { emit("out", outDec.decode(buf, { stream: true })); return buf.length; } });
  pyodide.setStderr({ write: (buf) => { emit("err", errDec.decode(buf, { stream: true })); return buf.length; } });
  pyodide.runPython(RUNNER);
  postMessage({ type: "ready" });
})().catch((e) => postMessage({ type: "fatal", text: String(e && e.message || e) }));

self.onmessage = async (event) => {
  const msg = event.data || {};
  if (msg.type !== "run") return;
  try {
    await ready;
    if (!pyodide) return;
    runId = msg.id; pend = ""; last = 0;
    used = { out: 0, err: 0 }; cut = { out: false, err: false };
    postMessage({ type: "started", id: msg.id });
    const t0 = performance.now();
    const run = pyodide.globals.get("__bilimdon_run");
    try { run(msg.code, msg.stdin || []); } finally { run.destroy(); }
    flush();
    postMessage({ type: "done", id: msg.id, ms: Math.round(performance.now() - t0) });
  } catch (e) {
    flush();
    postMessage({ type: "err", id: msg.id, text: String(e && e.message || e) + "\n" });
    postMessage({ type: "done", id: msg.id, ms: 0 });
  }
};
