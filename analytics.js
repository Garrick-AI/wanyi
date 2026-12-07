/* 萬一手冊 site statistics (GoatCounter: no cookies, no personal data).
   Counts page views and a few anonymous steps so we can see where visitors stop:
   start -> paywall-shown -> click-buy -> unlock-try, plus pdf-download, guide-cta and free-checklist.
   Nothing the visitor types into the handbook is ever sent. */
(function () {
  var GC = 'https://wanyi.goatcounter.com/count';
  if (/^(localhost|127\.|\[::1\])/.test(location.hostname) || location.protocol === 'file:') return;
  var s = document.createElement('script');
  s.async = true; s.src = 'https://gc.zgo.at/count.js'; s.setAttribute('data-goatcounter', GC);
  document.head.appendChild(s);

  var lang = /\/en\//.test(location.pathname) ? 'en-' : '';
  var guide = /\/guides\//.test(location.pathname);
  function ev(name, tries) {
    tries = tries || 0;
    if (window.goatcounter && window.goatcounter.count) {
      window.goatcounter.count({ path: lang + name, title: lang + name, event: true });
    } else if (tries < 20) {
      setTimeout(function () { ev(name, tries + 1); }, 500);
    }
  }
  var ACT = { start: function (b) { return 'start-' + (b.getAttribute('data-mode') || 'over'); },
              tounlock: function () { return 'view-unlock'; },
              verify: function () { return 'unlock-try'; },
              pdf: function () { return 'pdf-download'; },
              backup: function () { return 'backup-download'; } };
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest('a[href*="gumroad.com"]')) { ev('click-buy'); return; }
    if (t.closest('a[href*="wanyi-30-day-checklist.pdf"]')) { ev('free-checklist'); return; }
    if (guide && t.closest('.cta a, a.brand, .brand a')) { ev('guide-cta'); return; }
    var b = t.closest('[data-act]');
    if (b && ACT[b.getAttribute('data-act')]) ev(ACT[b.getAttribute('data-act')](b));
  }, true);

  /* Free printable checklist box on every Chinese guide page, placed just before the FAQ
     (or at the end of the article). Lives here so new guides get it without template changes. */
  if (guide && !lang) {
    document.addEventListener('DOMContentLoaded', function () {
      var art = document.querySelector('article');
      if (!art || document.querySelector('.freebox')) return;
      var box = document.createElement('div');
      box.className = 'freebox';
      box.setAttribute('style', 'border:1.5px dashed var(--accent,#C26A4A);border-radius:18px;padding:18px 20px;margin:28px 0;background:var(--card,#fff)');
      box.innerHTML =
        '<strong style="display:block;font-size:17px;color:var(--accent-dark,#9A4B30);margin-bottom:6px">免費下載：家人離世後首 30 日手續清單（可列印 PDF）</strong>' +
        '<p style="margin:0 0 12px">兩頁紙：一頁按時間順序剔手續，一頁用筆記低銀行、保險、強積金和重要文件放在哪裡。不用登記，直接下載。</p>' +
        '<a class="btn" href="../assets/free/wanyi-30-day-checklist.pdf" download>下載清單（PDF）</a>';
      var faq = null, hs = art.querySelectorAll('h2');
      for (var i = 0; i < hs.length; i++) if (/常見問題/.test(hs[i].textContent)) { faq = hs[i]; break; }
      if (faq) faq.parentNode.insertBefore(box, faq); else art.appendChild(box);
    });
  }

  if (!guide && window.MutationObserver) {
    var seen = false;
    var mo = new MutationObserver(function () {
      if (!seen && document.querySelector('a[href*="gumroad.com"]')) { seen = true; ev('paywall-shown'); mo.disconnect(); }
    });
    document.addEventListener('DOMContentLoaded', function () { mo.observe(document.body, { childList: true, subtree: true }); });
  }
})();
