/*
  ================================================================
  js/render/escape.js — makes text safe to place inside HTML
  ================================================================
  Listing text now comes from admin forms, so a title like
  27" monitor included or Ryzen <5> must not break the page markup.
  The renderers (buildCard.js, buildDetail.js, galleryGrid.js) wrap
  every piece of listing text in escapeHtml(). Load this file BEFORE
  them on any page that uses them.
  ================================================================
*/

/* Old browsers (A-109): iOS 9 and Chrome 49-50 have no NodeList.forEach, which the menu, gallery and FAQ scripts use.
   This file loads first on every page. */
if (typeof NodeList !== 'undefined' && NodeList.prototype && !NodeList.prototype.forEach) {
  NodeList.prototype.forEach = Array.prototype.forEach;
}

function escapeHtml(value) {
  return String(value === null || value === undefined ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
