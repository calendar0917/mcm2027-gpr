"""ChatGPT sender that can attach local files (docx/pdf/png) over the shared CDP chrome (port 9333).

Why: gpt_bridge.py only sends plain text, so GPT never sees the rendered document
(layout, tables, figures). This variant uploads files through CDP DOM.setFileInputFiles,
waits until the attachments are really attached, then types the prompt and reads the reply.

usage:
  python code/gpt_attach.py --attach paper/MCM2027_A.pdf --prompt-file notes/x.md \
      --out notes/x.json --timeout 2400
"""
import argparse, json, os, sys, time, urllib.request
import websocket

PORT = 9333


class C:
    def __init__(self, target_index=0):
        pages = [x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list'))
                 if x.get('type') == 'page']
        t = pages[target_index]
        self.ws = websocket.create_connection(t['webSocketDebuggerUrl'], timeout=120)
        self.i = 0

    def call(self, method, params=None):
        self.i += 1
        self.ws.send(json.dumps({'id': self.i, 'method': method, 'params': params or {}}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get('id') == self.i:
                if 'error' in m:
                    raise RuntimeError(f'{method}: {m["error"]}')
                return m.get('result', {})

    def js(self, expr):
        r = self.call('Runtime.evaluate', {'expression': expr, 'returnByValue': True,
                                          'awaitPromise': True})
        return r.get('result', {}).get('value')

    def js_obj(self, expr):
        """Evaluate and return the remote object (for objectId-based CDP calls)."""
        r = self.call('Runtime.evaluate', {'expression': expr, 'returnByValue': False})
        return r.get('result', {})

    def key(self, key, code, vk, modifiers=0):
        for typ in ('rawKeyDown', 'keyUp'):
            self.call('Input.dispatchKeyEvent', {'type': typ, 'key': key, 'code': code,
                                                'windowsVirtualKeyCode': vk,
                                                'nativeVirtualKeyCode': vk,
                                                'modifiers': modifiers})


STATE = """(() => {
  // Two message DOMs: [data-message-author-role] on the node, or (newer)
  // [data-conversation-role] on an sr-only heading inside the message block.
  // A stop button that survives streaming at 0x0 would otherwise pin busy forever.
  const visible = el => {
    if (!el) return false;
    const r = el.getBoundingClientRect();
    return r.width > 1 && r.height > 1;
  };
  let aud = [...document.querySelectorAll('[data-message-author-role]')];
  if (!aud.length) aud = [...document.querySelectorAll('[data-conversation-role]')];
  const role = e => e.getAttribute('data-message-author-role') ||
                     e.getAttribute('data-conversation-role') || '';
  const boxOf = e => e.closest('div.block-BQZwFn') || e.parentElement || e;
  const ass = aud.filter(e => role(e) === 'assistant');
  const last = ass[ass.length - 1] || null;
  const ed = ([...document.querySelectorAll('div.ProseMirror')].find(function(e){return e.offsetParent!==null && e.getBoundingClientRect().width>0;})||document.querySelector('div.ProseMirror'));
  const stop = [...document.querySelectorAll('button')].some(b => {
    const l = (b.getAttribute('aria-label') || b.innerText || '').trim();
    const hit = /^(Stop|Stop streaming|停止|停止生成|停止流式传输)$/.test(l) ||
                b.getAttribute('data-testid') === 'stop-button';
    return hit && visible(b);
  });
  return {
    conv: (location.pathname.match(/\\/c\\/([0-9a-f-]{36})/) || [])[1] || null,
    n_user: aud.filter(e => role(e) === 'user').length,
    n_assistant: ass.length,
    last_text: last ? (boxOf(last).innerText || '')
        .replace(/^(ChatGPT 说：|ChatGPT said:)\\s*/, '') : '',
    composer: ed ? (ed.innerText || '') : '',
    busy: stop,
    n_files: document.querySelectorAll('input[type=file]').length,
  };
})()"""

# how many attachment chips are on screen right now (ChatGPT renders each upload as a tile)
CHIPS = """(() => {
  const sel = '[data-testid*="attachment"], [class*="attachment"]';
  return [...document.querySelectorAll(sel)].length;
})()"""


def attach(c, path):
    p = os.path.abspath(path)
    if not os.path.isfile(p):
        sys.exit(f'no such file: {p}')
    before = c.js(CHIPS) or 0
    obj = c.js_obj("document.querySelector('input[type=file]')")
    oid = obj.get('objectId')
    if not oid:
        sys.exit('no input[type=file] on the page; is this a ChatGPT composer?')
    c.call('DOM.enable')
    c.call('DOM.setFileInputFiles', {'files': [p], 'objectId': oid})
    base = os.path.basename(p)
    # wait until the attachment shows up (tile count grows or the filename appears in DOM)
    t0 = time.time()
    while time.time() - t0 < 180:
        time.sleep(2)
        now = c.js(CHIPS) or 0
        named = c.js(f"document.body.innerText.includes({json.dumps(base)})")
        if now > before or named:
            time.sleep(3)  # let the upload finish
            print(f'attached {base} (chips {before}->{now}, named={named})', flush=True)
            return True
        if int(time.time() - t0) % 20 < 2:
            print(f'  waiting for {base} ... {int(time.time()-t0)}s', flush=True)
    print(f'WARN: {base} may not be attached', flush=True)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prompt-file', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--attach', action='append', default=[], help='file to upload (repeatable)')
    ap.add_argument('--timeout', type=int, default=1800)
    ap.add_argument('--settle', type=float, default=15.0)
    ap.add_argument('--reuse', action='store_true', help='stay on the current chat')
    ap.add_argument('--target-index', type=int, default=0)
    a = ap.parse_args()
    prompt = open(a.prompt_file, encoding='utf8').read()

    c = C(a.target_index)
    if not a.reuse:
        c.call('Page.enable')
        c.call('Page.navigate', {'url': 'https://chatgpt.com/'})
        for _ in range(60):
            time.sleep(2)
            if c.js("!!([...document.querySelectorAll('div.ProseMirror')].find(function(e){return e.offsetParent!==null && e.getBoundingClientRect().width>0;})||document.querySelector('div.ProseMirror'))"):
                break
    st = c.js(STATE) or {}
    print('start: assistant=%d files=%s' % (st.get('n_assistant', 0), st.get('n_files')),
          flush=True)
    if st.get('n_assistant') and not a.reuse:
        sys.exit('refusing: current page already has messages; use --reuse or a fresh chat')
    base_n, base_txt = st.get('n_assistant') or 0, st.get('last_text') or ''

    for f in a.attach:
        attach(c, f)

    c.js("([...document.querySelectorAll('div.ProseMirror')].find(function(e){return e.offsetParent!==null && e.getBoundingClientRect().width>0;})||document.querySelector('div.ProseMirror')).focus()")
    c.key('a', 'KeyA', 65, 2)
    c.key('Backspace', 'Backspace', 8)
    time.sleep(0.3)
    for i in range(0, len(prompt), 6000):
        c.call('Input.insertText', {'text': prompt[i:i + 6000]})
        time.sleep(0.05)
    time.sleep(0.5)
    n = c.js("(([...document.querySelectorAll('div.ProseMirror')].find(function(e){return e.offsetParent!==null && e.getBoundingClientRect().width>0;})||document.querySelector('div.ProseMirror'))||{}).innerText.length")
    print('composer chars: %s (prompt %d)' % (n, len(prompt)), flush=True)
    if not n or abs(n - len(prompt)) > 0.10 * len(prompt) + 50:
        sys.exit('composer does not hold the prompt')

    c.key('Enter', 'Enter', 13)
    t0 = time.time()
    last, last_change, first = '', time.time(), None
    while time.time() - t0 < a.timeout:
        time.sleep(3)
        st = c.js(STATE) or {}
        if first is None and (st.get('n_user') or 0) >= 1:
            first = time.time()
            print('accepted after %.1f s, conv=%s' % (first - t0, st.get('conv')), flush=True)
        txt = st.get('last_text') or ''
        if txt and txt != last:
            last, last_change = txt, time.time()
        if (st.get('n_assistant') or 0) > base_n and txt and txt != base_txt \
                and not st.get('busy') and time.time() - last_change > a.settle:
            break
        if int(time.time() - t0) % 60 < 3:
            print('  %4ds  chars=%d busy=%s' % (time.time() - t0, len(txt), st.get('busy')),
                  flush=True)
    st = c.js(STATE) or {}
    json.dump({'conversation_id': st.get('conv'), 'attached': a.attach,
               'n_assistant': st.get('n_assistant'), 'seconds': round(time.time() - t0),
               'reply': last}, open(a.out, 'w'), ensure_ascii=False, indent=1)
    print('reply chars', len(last), '->', a.out, flush=True)


if __name__ == '__main__':
    main()
