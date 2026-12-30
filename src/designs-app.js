document.getElementById('inquiry').addEventListener('submit', function (e) {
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
    location.href = 'mailto:hello@donghaigems.com?subject=' + encodeURIComponent('New designs inquiry - ' + f.store.value)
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
      _subject: 'New designs inquiry — ' + (f.store.value || 'Donghai Gems'),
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

document.querySelectorAll('.dz-gallery').forEach(function (g) {
  var main = g.querySelector('.dz-main img');
  var thumbs = g.querySelectorAll('.dz-thumbs button');
  thumbs.forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (!main) return;
      main.src = btn.getAttribute('data-src');
      main.alt = btn.getAttribute('data-alt') || main.alt;
      thumbs.forEach(function (b) { b.classList.toggle('active', b === btn); });
    });
  });
});

document.addEventListener('click', function (e) {
  var ask = e.target.closest('[data-ask]');
  if (!ask) return;
  var name = ask.getAttribute('data-ask');
  var f = document.getElementById('inquiry');
  if (!f) return;
  if (ask.tagName === 'A') e.preventDefault();
  if (f.sign) f.sign.value = name;
  if (f.note) {
    var line = ask.getAttribute('data-note') || ('Interested in ' + name + '.');
    if (!f.note.value.trim()) f.note.value = line;
    else if (f.note.value.indexOf(name) === -1) f.note.value += '\n' + line;
  }
  var contact = document.getElementById('contact');
  if (contact) contact.scrollIntoView({ behavior: 'smooth', block: 'start' });
  setTimeout(function () {
    var store = document.getElementById('f-store');
    if (store) store.focus({ preventScroll: true });
  }, 450);
});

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
