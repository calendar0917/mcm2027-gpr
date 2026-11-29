"""Minimal, DOM-change-tolerant ChatGPT sender over the shared CDP chrome (port 9333).

The team bridge (/home/calendar/DS Bot/tools/chatgpt-ask.py) still looks for the old
message DOM (div.block-* / data-conversation-role), which no longer exists; here the
assistant count and reply text are read from [data-message-author-role] instead.

usage: gpt_bridge.py --prompt-file notes/x.md --out notes/x.json [--timeout 1800]
"""
import argparse, json, sys, time, urllib.request
import websocket

PORT = 9333


class C:
    def __init__(self):
        t = [x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list'))
             if x.get('type') == 'page'][0]
        self.ws = websocket.create_connection(t['webSocketDebuggerUrl'], timeout=120)
        self.i = 0

    def call(self, method, params=None):
        self.i += 1
        self.ws.send(json.dumps({'id': self.i, 'method': method, 'params': params or {}}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get('id') == self.i:
                return m.get('result', {})

    def js(self, expr):
        r = self.call('Runtime.evaluate', {'expression': expr, 'returnByValue': True,
                                          'awaitPromise': True})
        return r.get('result', {}).get('value')

    def key(self, key, code, vk, modifiers=0):
        for typ in ('rawKeyDown', 'keyUp'):
            self.call('Input.dispatchKeyEvent', {'type': typ, 'key': key, 'code': code,
                                                'windowsVirtualKeyCode': vk,
                                                'nativeVirtualKeyCode': vk,
                                                'modifiers': modifiers})


STATE = """(() => {
  // ChatGPT ships two message DOMs: [data-message-author-role] on the node itself,
  // and (newer) [data-conversation-role] on an sr-only heading whose ancestor is the
  // message block. Support both, and never report busy for a zero-sized stop button
  // (a hidden leftover after streaming finishes would hang the poller forever).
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
  const ed = document.querySelector('div.ProseMirror');
  const stop = [...document.querySelectorAll('button')].some(b => {
    const l = (b.getAttribute('aria-label') || b.innerText || '').trim();
    const hit = /^(Stop|Stop streaming|停止|停止生成|停止流式传输)$/.test(l) ||
                b.getAttribute('data-testid') === 'stop-button';
    return hit && visible(b);
  });
  const model = [...document.querySelectorAll('button')]
      .find(b => (b.getAttribute('aria-label') || '') === '选择 ChatGPT 模型');
  const lastText = last ? (boxOf(last).innerText || '')
      .replace(/^(ChatGPT 说：|ChatGPT said:)\\s*/, '') : '';
  return {
    conv: (location.pathname.match(/\\/c\\/([0-9a-f-]{36})/) || [])[1] || null,
    dom: aud.length && role(aud[0]) ? (aud[0].hasAttribute('data-conversation-role')
        ? 'conversation-role' : 'author-role') : 'none',
    n_user: aud.filter(e => role(e) === 'user').length,
    n_assistant: ass.length,
    last_text: lastText,
    composer: ed ? (ed.innerText || '') : '',
    busy: stop,
    model: model ? (model.innerText || '').trim() : '',
  };
})()"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prompt-file', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--timeout', type=int, default=1800)
    ap.add_argument('--settle', type=float, default=10.0)
    ap.add_argument('--reuse', action='store_true', help='stay on the current page')
    a = ap.parse_args()
    prompt = open(a.prompt_file, encoding='utf8').read()

    c = C()
    if not a.reuse:
        c.call('Page.enable')
        c.call('Page.navigate', {'url': 'https://chatgpt.com/'})
        for _ in range(40):
            time.sleep(2)
            if c.js("!!document.querySelector('div.ProseMirror')"):
                break
    st = c.js(STATE) or {}
    print('start: model=%r assistant=%d' % (st.get('model'), st.get('n_assistant', 0)), flush=True)
    if st.get('n_assistant'):
        sys.exit('refusing: current page already has messages; use a new chat')

    # clear + type
    c.js("document.querySelector('div.ProseMirror').focus()")
    c.key('a', 'KeyA', 65, 2)
    c.key('Backspace', 'Backspace', 8)
    time.sleep(0.3)
    for i in range(0, len(prompt), 6000):
        c.call('Input.insertText', {'text': prompt[i:i + 6000]})
        time.sleep(0.05)
    time.sleep(0.5)
    n = c.js("(document.querySelector('div.ProseMirror')||{}).innerText.length")
    print('composer chars: %s (prompt %d)' % (n, len(prompt)), flush=True)
    if not n or abs(n - len(prompt)) > 0.05 * len(prompt):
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
        if (st.get('n_assistant') or 0) >= 1 and txt and not st.get('busy') \
                and time.time() - last_change > a.settle:
            break
        if int(time.time() - t0) % 60 < 3:
            print('  %4ds  chars=%d busy=%s' % (time.time() - t0, len(txt), st.get('busy')), flush=True)
    st = c.js(STATE) or {}
    json.dump({'conversation_id': st.get('conv'), 'model': st.get('model'),
               'n_assistant': st.get('n_assistant'), 'seconds': round(time.time() - t0),
               'reply': last}, open(a.out, 'w'), ensure_ascii=False, indent=1)
    print('reply chars', len(last), '->', a.out, flush=True)


if __name__ == '__main__':
    main()
