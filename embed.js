// Shown inside the Google Sites pages: its menu replaces our header.
if (window.self !== window.top) {
  document.documentElement.classList.add('embedded');
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('a[href^="http"], a[href^="mailto:"]').forEach(function (a) {
      a.target = '_blank';
      a.rel = 'noopener';
    });
  });
}
