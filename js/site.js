(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // 2027 calendar. Edit here: date is null until the series posts it.
  var EVENTS = [
    { date: '2027-04-16', label: 'Apr 16–18', name: 'GRIDLIFE CMP', where: 'Kershaw, SC', series: 'GRIDLIFE', rides: true },
    { date: '2027-06-04', label: 'Jun 4–6', name: 'GRIDLIFE Gingerman', where: 'South Haven, MI', series: 'GRIDLIFE', rides: true },
    { date: '2027-07-23', label: 'Jul 23–25', name: 'GRIDLIFE Watkins Glen', where: 'Watkins Glen, NY', series: 'GRIDLIFE', rides: true },
    { date: '2027-08-20', label: 'Aug 20–21', name: 'GRIDLIFE Lime Rock Park', where: 'Lakeville, CT', series: 'GRIDLIFE', rides: true },
    { date: '2027-09-10', label: 'Sep 10–12', name: 'GRIDLIFE VIR', where: 'Alton, VA', series: 'GRIDLIFE', rides: true },
    { date: null, name: 'Great Lakes Pro-Am Round 1', where: 'Lake Erie Speedway, PA', series: 'Pro-Am', rides: false },
    { date: null, name: 'Great Lakes Pro-Am Rounds 2 + 3', where: 'Lake Erie Speedway, PA', series: 'Pro-Am', rides: false },
    { date: null, name: 'Great Lakes Pro-Am Round 4', where: 'Lake Erie Speedway, PA', series: 'Pro-Am', rides: false },
    { date: null, name: 'Spring MatsErie', where: 'Lake Erie Speedway, PA', series: 'Grassroots', rides: true },
    { date: null, name: 'Summer MatsErie', where: 'Lake Erie Speedway, PA', series: 'Grassroots', rides: true },
    { date: null, name: 'Neon Glow', where: 'Lake Erie Speedway, PA', series: 'Grassroots', rides: true },
    { date: null, name: 'Fall MatsErie', where: 'Lake Erie Speedway, PA', series: 'Grassroots', rides: true },
    { date: null, name: 'Holley Ford Fest', where: 'Bowling Green, KY', series: 'Show', rides: false }
  ];
  var COLORS = { GRIDLIFE: 'blue', 'Pro-Am': 'purple', Grassroots: 'teal', Show: 'pink' };
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function day(s) { var p = s.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]); }

  // Mobile menu
  var tog = $('.nav-toggle'), nav = $('.nav');
  if (tog && nav) tog.addEventListener('click', function () {
    var open = nav.classList.toggle('open'); tog.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // Countdown to the next dated event
  var cd = $('[data-countdown]');
  if (cd) {
    var now = new Date(), next = EVENTS.filter(function (e) { return e.date && day(e.date) >= new Date(now.getFullYear(), now.getMonth(), now.getDate()); })[0];
    if (next) {
      $('[data-days]', cd).textContent = Math.round((day(next.date) - new Date(now.getFullYear(), now.getMonth(), now.getDate())) / 864e5);
      $('[data-next]', cd).textContent = next.name + ' · ' + next.label + ' · ' + next.where;
    } else { cd.hidden = true; }
  }

  // Schedule lists
  $$('[data-events]').forEach(function (box) {
    var limit = box.getAttribute('data-events') === 'short';
    function draw(filter) {
      box.textContent = '';
      EVENTS.filter(function (e) { return (!limit || e.series === 'GRIDLIFE') && (!filter || filter === 'all' || e.series === filter); }).forEach(function (e) {
        var r = el('div', 'event row');
        r.appendChild(el('p', 'd date' + (e.date ? '' : ' tbd'), e.date ? e.label : 'TBD'));
        var w = el('div', 'what'); w.appendChild(el('b', '', e.name)); w.appendChild(el('span', 'small mute', e.where)); r.appendChild(w);
        r.appendChild(el('p', 'k series ' + COLORS[e.series], e.series));
        var ride = el('div', 'ride'); if (e.rides) { var a = el('a', 'pill', 'Free ride-alongs'); a.href = 'index.html#ride'; ride.appendChild(a); } r.appendChild(ride);
        box.appendChild(r);
      });
    }
    draw('all');
    box.drawFilter = draw;
  });

  // Filter chips (schedule series, media type). Single choice.
  $$('[data-filter]').forEach(function (group) {
    var target = group.getAttribute('data-filter');
    group.addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      $$('button', group).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      var v = b.value;
      if (target === 'events') { $$('[data-events]').forEach(function (bx) { bx.drawFilter(v); }); }
      if (target === 'media') {
        var n = 0;
        $$('[data-kind]').forEach(function (t) { var show = v === 'all' || t.getAttribute('data-kind') === v; t.hidden = !show; if (show) n++; });
        var c = $('[data-media-count]'); if (c) c.textContent = n;
      }
    });
  });

  // Goal chips (multi choice) feed a hidden field
  $$('[data-goals]').forEach(function (group) {
    var out = $('input[name=goals]');
    group.addEventListener('click', function (ev) {
      var b = ev.target.closest('button'); if (!b) return;
      b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      if (out) out.value = $$('button[aria-pressed=true]', group).map(function (x) { return x.textContent; }).join(', ');
    });
  });

  // Partnership inquiry form (Netlify Forms)
  // Autosave long forms in this browser so they can be finished later
  $$('form[data-autosave]').forEach(function (f) {
    var key = f.getAttribute('data-autosave'), saved = {};
    try { saved = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
    $$('input:not([type=hidden]), textarea, select', f).forEach(function (el) { if (el.name && saved[el.name] != null) el.value = saved[el.name]; });
    f.addEventListener('input', function () {
      var data = {};
      $$('input:not([type=hidden]), textarea, select', f).forEach(function (el) { if (el.name && el.name !== 'website') data[el.name] = el.value; });
      try { localStorage.setItem(key, JSON.stringify(data)); } catch (e) {}
    });
  });

  var form = $('form[data-inquiry]');
  if (form) form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var msg = $('[data-form-msg]'), btn = $('button[type=submit]', form);
    btn.disabled = true;
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
      .then(function (r) { if (!r.ok) throw new Error(r.status); if (!form.hasAttribute('data-autosave')) form.reset(); $$('[data-goals] button').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); msg.className = 'note'; msg.textContent = form.getAttribute('data-ok') || 'Got it. One of us will be in touch within a couple of days. Probably from a trailer.'; })
      .catch(function () { msg.className = 'note err'; msg.textContent = 'That did not send. Please try again, or message us on Instagram @jacksandjokersgarage.'; })
      .then(function () { msg.hidden = false; btn.disabled = false; });
  });

  // Partner links: count each click out to a partner store in Google Analytics.
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[data-out]');
    if (a && typeof window.gtag === 'function') {
      window.gtag('event', 'partner_click', { partner: a.getAttribute('data-out'), part: a.getAttribute('data-part') || '', transport_type: 'beacon' });
    }
    var c = ev.target.closest && ev.target.closest('[data-copy]');
    if (c) {
      var code = c.getAttribute('data-copy'), done = function () { c.textContent = 'Copied'; setTimeout(function () { c.textContent = 'Copy'; }, 1600); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(code).then(done, function () {});
    }
  });
})();
