/* =============================================================================
   nationalcourier.pk  —  main.js
   Site-wide behaviours: mobile nav drawer, dropdown nav, FAQ accordion,
   smooth anchor scroll. No frameworks. No external deps. Vanilla ES6.
   ============================================================================= */

(function () {
  'use strict';

  // ---------------------------------------------------------------------------
  // 1. MOBILE NAV DRAWER
  //    Toggle the off-canvas nav on tap; trap scroll while open; close on
  //    Escape; close on link click.
  // ---------------------------------------------------------------------------
  function initNavToggle() {
    var btn = document.querySelector('[data-nav-toggle]');
    var nav = document.querySelector('[data-site-nav]');
    if (!btn || !nav) return;

    function open() {
      btn.setAttribute('aria-expanded', 'true');
      nav.setAttribute('data-open', 'true');
      document.documentElement.style.overflow = 'hidden';
    }
    function close() {
      btn.setAttribute('aria-expanded', 'false');
      nav.setAttribute('data-open', 'false');
      document.documentElement.style.overflow = '';
    }
    function toggle() {
      if (btn.getAttribute('aria-expanded') === 'true') { close(); } else { open(); }
    }

    btn.addEventListener('click', toggle);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') close();
    });
    // Close drawer when a nav sublink is tapped (mobile only)
    nav.addEventListener('click', function (e) {
      if (e.target.closest('.site-nav__sublink') && window.matchMedia('(max-width: 919px)').matches) {
        close();
      }
    });
    // If viewport widens past mobile breakpoint while open, close.
    window.addEventListener('resize', function () {
      if (window.matchMedia('(min-width: 920px)').matches && btn.getAttribute('aria-expanded') === 'true') {
        close();
      }
    });
  }


  // ---------------------------------------------------------------------------
  // 2. NAV DROPDOWN GROUPS
  //    Mobile: tap a group label to expand/collapse its sublist (one open at
  //    a time). Desktop: hover/focus handled in CSS, but we also enable a
  //    click-toggle for accessibility.
  // ---------------------------------------------------------------------------
  function initNavGroups() {
    var groups = document.querySelectorAll('[data-nav-group]');
    if (!groups.length) return;

    groups.forEach(function (group) {
      var label = group.querySelector('[data-nav-group-label]');
      if (!label) return;

      label.addEventListener('click', function (e) {
        // On desktop with hover available, let CSS handle it
        var isDesktop = window.matchMedia('(min-width: 920px)').matches;
        if (isDesktop) return;

        e.preventDefault();
        var isOpen = group.getAttribute('data-open') === 'true';
        // Close siblings first on mobile
        groups.forEach(function (g) { g.setAttribute('data-open', 'false'); });
        if (!isOpen) { group.setAttribute('data-open', 'true'); }
      });
    });
  }


  // ---------------------------------------------------------------------------
  // 3. FAQ ACCORDION
  //    Click or Enter/Space on question toggles. Multiple can be open.
  //    Updates aria-expanded for assistive tech.
  // ---------------------------------------------------------------------------
  function initFAQ() {
    var items = document.querySelectorAll('[data-faq-item]');
    if (!items.length) return;

    items.forEach(function (item) {
      var btn = item.querySelector('[data-faq-question]');
      if (!btn) return;

      function toggle() {
        var isOpen = item.getAttribute('data-open') === 'true';
        item.setAttribute('data-open', isOpen ? 'false' : 'true');
        btn.setAttribute('aria-expanded', isOpen ? 'false' : 'true');
      }

      btn.addEventListener('click', toggle);
      btn.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          toggle();
        }
      });
    });
  }


  // ---------------------------------------------------------------------------
  // 4. SMOOTH ANCHOR SCROLL with header offset
  //    For in-page anchor links — accounts for the sticky header height.
  // ---------------------------------------------------------------------------
  function initAnchorScroll() {
    function getHeaderOffset() {
      var header = document.querySelector('.site-header');
      return header ? header.offsetHeight + 8 : 0;
    }

    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[href^="#"]');
      if (!a) return;
      var href = a.getAttribute('href');
      if (href === '#' || href.length < 2) return;
      var target = document.querySelector(href);
      if (!target) return;
      e.preventDefault();
      var top = target.getBoundingClientRect().top + window.pageYOffset - getHeaderOffset();
      window.scrollTo({ top: top, behavior: 'smooth' });
      // Update URL hash without jumping
      history.pushState(null, '', href);
      // Move focus for a11y
      target.setAttribute('tabindex', '-1');
      target.focus({ preventScroll: true });
    });
  }


  // ---------------------------------------------------------------------------
  // 5. INITIALIZATION
  // ---------------------------------------------------------------------------
  function init() {
    initNavToggle();
    initNavGroups();
    initFAQ();
    initAnchorScroll();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
