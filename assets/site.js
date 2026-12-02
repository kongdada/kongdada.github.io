(function () {
  var saved = localStorage.getItem('toughnk-theme');
  if (saved === 'dark' || saved === 'light') {
    document.documentElement.setAttribute('data-theme', saved);
  }

  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.getElementById('themeToggle');
    if (btn) {
      btn.addEventListener('click', function () {
        var cur = document.documentElement.getAttribute('data-theme') || 'light';
        var next = cur === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('toughnk-theme', next);
      });
    }

    // Article page enhancements (matches liziran.com paper layout for all 23 posts)
    var article = document.querySelector('article');
    if (article) {
      if (!article.querySelector('.back-link')) {
        var back = document.createElement('a');
        back.className = 'back-link';
        back.href = '/';
        back.textContent = '← 所有文章';
        article.insertBefore(back, article.firstChild);
      }

      // Format ISO date (YYYY-MM-DD) in article header as "YYYY年M月D日"
      article.querySelectorAll('.meta-row > span:first-child').forEach(function (span) {
        var m = span.textContent.trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
        if (m) {
          span.textContent = m[1] + '年' + parseInt(m[2], 10) + '月' + parseInt(m[3], 10) + '日';
        }
      });

      // Move page footer inside the paper card (liziran.com .paper-footer style)
      var mainSheet = document.querySelector('.layout > main');
      var bodyFooter = document.querySelector('body > .site-footer');
      if (mainSheet && bodyFooter) {
        mainSheet.appendChild(bodyFooter);
      }
    }

    // Copy buttons for code blocks
    document.querySelectorAll('.copy-btn').forEach(function (el) {
      el.addEventListener('click', function () {
        var pre = el.parentElement.querySelector('pre');
        var text = pre ? pre.innerText : el.parentElement.innerText.replace(/^复制\s*/, '');
        navigator.clipboard.writeText(text.trim()).then(function () {
          el.textContent = '已复制';
          setTimeout(function () { el.textContent = '复制'; }, 1500);
        });
      });
    });

    // Search filter for home & archive pages
    var searchInput = document.getElementById('searchInput');
    if (searchInput) {
      var items = Array.from(document.querySelectorAll('[data-search-item]'));
      var empty = document.getElementById('emptyState');
      searchInput.addEventListener('input', function () {
        var q = searchInput.value.trim().toLowerCase();
        var visible = 0;
        items.forEach(function (item) {
          var hay = (item.innerText + ' ' + (item.getAttribute('data-keywords') || '')).toLowerCase();
          var show = !q || hay.indexOf(q) !== -1;
          item.style.display = show ? '' : 'none';
          if (show) visible++;
        });
        document.querySelectorAll('.year-group').forEach(function (g) {
          var any = Array.from(g.querySelectorAll('[data-search-item]')).some(function (el) {
            return el.style.display !== 'none';
          });
          g.style.display = any ? '' : 'none';
        });
        if (empty) empty.style.display = visible === 0 ? 'block' : 'none';
      });
    }
  });
})();
