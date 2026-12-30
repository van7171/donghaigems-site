const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
const byId = id => SIGNS.find(s => s.id === id);

function mailtoFor(s) {
  const subject = `Wholesale inquiry — ${s.name} (${s.no})`;
  const body = `Hi Donghai Gems,\n\nI'm interested in the ${s.name} bracelet (${s.no}).\n\nStore name:\nCity / state:\nQuantity (30 pcs minimum per design):\n\nThank you.`;
  return `mailto:hello@donghaigems.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
}

function setFilter(el) {
  $$('.filters .chip').forEach(c => {
    const on = c.dataset.el === el;
    c.classList.toggle('active', on);
    c.setAttribute('aria-pressed', on ? 'true' : 'false');
  });
  let visible = 0;
  $$('#collection-groups .group').forEach(g => {
    const show = el === 'all' || g.dataset.el === el;
    g.hidden = !show;
    if (show) visible += g.querySelectorAll('.p-card').length;
  });
  const count = $('#collection-count');
  if (count) count.textContent = el === 'all' ? `Showing all ${visible} designs` : `Showing ${visible} ${el} signs`;
}

let lastFocus = null;

function openModal(modal) {
  lastFocus = document.activeElement;
  modal.hidden = false;
  document.body.style.overflow = 'hidden';
  const close = modal.querySelector('.modal-close');
  if (close) close.focus();
}

function closeModal(modal) {
  if (!modal || modal.hidden) return;
  modal.hidden = true;
  if (!$('.modal:not([hidden])')) document.body.style.overflow = '';
  if (lastFocus && document.contains(lastFocus) && typeof lastFocus.focus === 'function') lastFocus.focus();
}

function openDetail(id) {
  const s = byId(id);
  if (!s) return;
  const modal = $('#detailModal');
  $('#detailContent').innerHTML = `
    <div class="detail-media">
      <img id="detailImg" src="${s.warm}" alt="${s.name} crystal bracelet styled in warm light" width="470" height="470">
      <div class="detail-thumbs" role="group" aria-label="Image view">
        <button type="button" class="active" data-view="warm">Styled photo</button>
        <button type="button" data-view="white">White background</button>
      </div>
    </div>
    <div class="detail-body">
      <div class="eyebrow">${s.no} · ${s.element} sign · ${s.dates}</div>
      <h2 id="detailTitle">${s.name}</h2>
      <div class="theme">${s.theme}</div>
      <p class="story">${s.story}</p>
      <blockquote class="gift"><span>Gift note</span>“${s.gift}”</blockquote>
      <h3>Stones &amp; sizes <small>Approximate; supplier naming</small></h3>
      <ul class="specs">${s.specs.map(x => `<li>${x}</li>`).join('')}</ul>
      <p class="fine">AI-styled imagery. Stone colors, patterns and inclusions vary from piece to piece. For bead order, exact sizes and supplier naming, check the material sheet and the physical piece.</p>
      <div class="detail-actions">
        <button type="button" class="btn" data-ask="${s.id}">Ask about ${s.name}</button>
        <button type="button" class="btn-ghost" data-close-modal>Back to collection</button>
      </div>
    </div>`;
  openModal(modal);
  $$('#detailContent .detail-thumbs button').forEach(btn => {
    btn.addEventListener('click', () => {
      const white = btn.dataset.view === 'white';
      const img = $('#detailImg');
      img.src = white ? s.white : s.warm;
      img.alt = white ? `${s.name} crystal bracelet on white background` : `${s.name} crystal bracelet styled in warm light`;
      $$('#detailContent .detail-thumbs button').forEach(b => b.classList.toggle('active', b === btn));
    });
  });
}

$('#detailContent').addEventListener('click', e => {
  const ask = e.target.closest('[data-ask]');
  if (!ask) return;
  const s = byId(ask.dataset.ask);
  if (s) {
    const f = $('#inquiry');
    if (f) {
      if (f.sign) f.sign.value = `${s.name} (${s.no})`;
      if (f.note) {
        const line = `Interested in ${s.name} (${s.no}, ${s.element} sign).`;
        if (!f.note.value.trim()) f.note.value = line;
        else if (!f.note.value.includes(s.name)) f.note.value += '\n' + line;
      }
    }
  }
  closeModal($('#detailModal'));
  if (s) {
    const contact = $('#contact');
    if (contact) contact.scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(() => { const store = $('#f-store'); if (store) store.focus({ preventScroll: true }); }, 450);
  }
});

const groupsEl = $('#collection-groups');
groupsEl.addEventListener('click', e => {
  const card = e.target.closest('.p-card');
  if (card) openDetail(card.dataset.sign);
});
groupsEl.addEventListener('keydown', e => {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  const card = e.target.closest('.p-card');
  if (!card) return;
  e.preventDefault();
  openDetail(card.dataset.sign);
});

$$('.filters .chip').forEach(chip => {
  chip.addEventListener('click', () => setFilter(chip.dataset.el));
});

$$('.el .signs a').forEach(a => {
  a.addEventListener('click', () => setFilter(a.dataset.el));
});

document.addEventListener('click', e => {
  const ask = e.target.closest('[data-ask]');
  if (!ask || ask.closest('#detailContent')) return;
  const name = ask.getAttribute('data-ask');
  const f = $('#inquiry');
  if (!f) return;
  if (ask.tagName === 'A') e.preventDefault();
  if (f.sign) f.sign.value = name;
  if (f.note) {
    const line = ask.getAttribute('data-note') || `Interested in ${name}.`;
    if (!f.note.value.trim()) f.note.value = line;
    else if (!f.note.value.includes(name)) f.note.value += '\n' + line;
  }
  const contact = $('#contact');
  if (contact) contact.scrollIntoView({ behavior: 'smooth', block: 'start' });
  setTimeout(() => { const store = $('#f-store'); if (store) store.focus({ preventScroll: true }); }, 450);
});

document.addEventListener('click', e => {
  const closer = e.target.closest('[data-close-modal]');
  if (closer) {
    const modal = closer.closest('.modal');
    if (modal) closeModal(modal);
  }
});

$('#detailModal').addEventListener('click', e => {
  if (e.target === e.currentTarget) closeModal(e.currentTarget);
});

document.addEventListener('keydown', e => {
  const open = $$('.modal').find(m => !m.hidden);
  if (!open) return;
  if (e.key === 'Escape') { closeModal(open); return; }
  if (e.key !== 'Tab') return;
  const items = $$('a[href],button:not([disabled]),input:not([disabled]),textarea:not([disabled]),select:not([disabled]),[tabindex]:not([tabindex="-1"])', open).filter(el => el.offsetParent !== null);
  if (!items.length) return;
  const first = items[0];
  const last = items[items.length - 1];
  if (e.shiftKey && document.activeElement === first) {
    e.preventDefault();
    last.focus();
  } else if (!e.shiftKey && document.activeElement === last) {
    e.preventDefault();
    first.focus();
  }
});

$('#inquiry').addEventListener('submit', function (e) {
  e.preventDefault();
  var f = e.target;
  var btn = f.querySelector('button[type=submit]');
  var note = f.querySelector('.form-note');
  var ok = f.querySelector('.form-ok');
  if (ok) ok.hidden = true;
  if (note) note.hidden = true;
  btn.disabled = true;
  btn.textContent = 'Sending…';
  var finish = function () {
    btn.disabled = false;
    btn.textContent = 'Send inquiry';
  };
  var mailto = function () {
    var body = ['Store: ' + f.store.value, 'City: ' + f.city.value, 'Email: ' + f.email.value,
                'Price band: ' + f.band.value, '', f.note.value].join('\n');
    location.href = 'mailto:hello@donghaigems.com?subject=' + encodeURIComponent('Wholesale inquiry - ' + f.store.value)
                  + '&body=' + encodeURIComponent(body);
    if (note) note.hidden = false;
  };
  fetch('https://formsubmit.co/ajax/hello@donghaigems.com', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
    body: JSON.stringify({
      store: f.store.value,
      city: f.city.value,
      email: f.email.value,
      band: f.band.value,
      sign: f.sign ? f.sign.value : '',
      note: f.note.value,
      _subject: 'New wholesale inquiry — ' + (f.store.value || 'Donghai Gems'),
      _template: 'table',
      _captcha: 'false',
      _replyto: f.email.value,
      _honey: f._honey ? f._honey.value : ''
    })
  }).then(function (r) { return r.json(); }).then(function (res) {
    finish();
    if (res && String(res.success) === 'true') {
      f.reset();
      if (ok) ok.hidden = false;
    } else {
      mailto();
    }
  }).catch(function () {
    finish();
    mailto();
  });
});

var toTop = document.getElementById('toTop');
var header = document.querySelector('header');
var onScroll = function () {
  var y = window.scrollY || document.documentElement.scrollTop;
  if (toTop) toTop.classList.toggle('show', y > 700);
  if (header) header.classList.toggle('scrolled', y > 8);
};
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

document.addEventListener('click', function (e) {
  var btn = e.target.closest('[data-copy]');
  if (!btn) return;
  var text = btn.getAttribute('data-copy');
  var reset = function () {
    btn.textContent = 'Copy email';
  };
  var done = function () {
    btn.textContent = 'Copied';
    setTimeout(reset, 2000);
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(done, function () { btn.textContent = text; });
  } else {
    btn.textContent = text;
  }
});
