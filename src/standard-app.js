const STONES = __STD_DATA__;
const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
const byId = id => STONES.find(s => s.id === id);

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
      <img id="detailImg" src="${s.images[0].src}" alt="${s.images[0].alt}" width="470" height="470">
      <div class="detail-thumbs" role="group" aria-label="Image view">
        ${s.images.map((img, i) => `<button type="button"${i === 0 ? ' class="active"' : ''} data-src="${img.src}" data-alt="${img.alt}" aria-label="Photo ${i + 1} of ${s.name}"><img src="${img.src}" alt="" width="56" height="56"></button>`).join('')}
      </div>
    </div>
    <div class="detail-body">
      <div class="eyebrow"><span class="stone-dot" style="background:${s.dot}"></span>Standard style · ${s.no}</div>
      <h2 id="detailTitle">${s.name}</h2>
      <div class="theme">${s.theme}</div>
      <p class="story">${s.desc}</p>
      <h3>Style details <small>Confirmed on your sheet</small></h3>
      <ul class="specs">
        <li>Stone: ${s.stone}</li>
        <li>Bead size: 6, 8 and 10 mm quoted on request</li>
        <li>Dye status: stated on every packing list</li>
        <li>Minimum: 30 pieces per design</li>
      </ul>
      <p class="fine">Natural stone; colour and inclusions vary from piece to piece. Photos show the style; bead size and grade are confirmed on your sheet.</p>
      <div class="detail-actions">
        <button type="button" class="btn" data-ask="${s.name}" data-note="Interested in ${s.name} (standard style). Please send prices and lead time.">Ask about ${s.name}</button>
        <button type="button" class="btn-ghost" data-close-modal>Back to collection</button>
      </div>
    </div>`;
  openModal(modal);
  $$('#detailContent .detail-thumbs button').forEach(btn => {
    btn.addEventListener('click', () => {
      const img = $('#detailImg');
      img.src = btn.getAttribute('data-src');
      img.alt = btn.getAttribute('data-alt') || img.alt;
      $$('#detailContent .detail-thumbs button').forEach(b => b.classList.toggle('active', b === btn));
    });
  });
}

$('#detailContent').addEventListener('click', e => {
  const ask = e.target.closest('[data-ask]');
  if (!ask) return;
  const f = $('#inquiry');
  const name = ask.getAttribute('data-ask');
  if (f) {
    if (f.sign) f.sign.value = name;
    if (f.note) {
      const line = ask.getAttribute('data-note') || `Interested in ${name}.`;
      if (!f.note.value.trim()) f.note.value = line;
      else if (!f.note.value.includes(name)) f.note.value += '\n' + line;
    }
  }
  closeModal($('#detailModal'));
  const contact = $('#contact');
  if (contact) contact.scrollIntoView({ behavior: 'smooth', block: 'start' });
  setTimeout(() => { const store = $('#f-store'); if (store) store.focus({ preventScroll: true }); }, 450);
});

const gridEl = $('.p-grid');
gridEl.addEventListener('click', e => {
  const card = e.target.closest('.p-card');
  if (card) openDetail(card.dataset.stone);
});
gridEl.addEventListener('keydown', e => {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  const card = e.target.closest('.p-card');
  if (!card) return;
  e.preventDefault();
  openDetail(card.dataset.stone);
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
  if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
    const btns = $$('#detailContent .detail-thumbs button');
    if (!btns.length) return;
    const idx = btns.findIndex(b => b.classList.contains('active'));
    if (idx === -1) return;
    e.preventDefault();
    const next = (idx + (e.key === 'ArrowRight' ? 1 : -1) + btns.length) % btns.length;
    btns[next].click();
    btns[next].focus();
    return;
  }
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
    location.href = 'mailto:hello@donghaigems.com?subject=' + encodeURIComponent('Standard styles inquiry - ' + f.store.value)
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
      _subject: 'Standard styles inquiry — ' + (f.store.value || 'Donghai Gems'),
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
