/* Tables on a phone. A short one becomes a card per row, with each value next to its column's name. A long one scrolls
   sideways with its first column held in place and a line saying so. Without this script tables still scroll. */
(function () {
  "use strict";
  var PHONE = window.matchMedia("(max-width: 640px)");
  var MOST_CARDS = 14; // past this many rows, cards make the page too long to compare anything

  function headings(table) {
    var row = table.tHead && table.tHead.rows[table.tHead.rows.length - 1];
    if (!row) {
      row = table.rows[0];
      if (!row || row.querySelector("td")) return null;
    }
    return Array.prototype.map.call(row.cells, function (cell) { return cell.textContent.trim(); });
  }

  function bodyRows(table) {
    return Array.prototype.filter.call(table.rows, function (row) { return row.querySelector("td"); });
  }

  function isPlainGrid(table) {
    return !table.querySelector("[colspan]:not([colspan='1']), [rowspan]:not([rowspan='1']), table");
  }

  function stack(table, names, rows) {
    rows.forEach(function (row) {
      Array.prototype.forEach.call(row.cells, function (cell, i) {
        cell.setAttribute("data-label", names[i] || "");
        if (cell.firstElementChild && cell.firstElementChild.className === "bk-cell" && cell.children.length === 1) return;
        var inner = document.createElement("div");
        inner.className = "bk-cell";
        while (cell.firstChild) inner.appendChild(cell.firstChild);
        cell.appendChild(inner);
      });
    });
    table.classList.add("bk-stack");
  }

  function fit(table) {
    var box = table.closest(".bk-table-box") || table;
    if (!PHONE.matches) {
      table.classList.remove("bk-stack", "bk-hold");
      if (box === table && table.offsetWidth > table.parentNode.clientWidth + 2) table.classList.add("bk-scroll");
      if (box.previousElementSibling && box.previousElementSibling.className === "bk-swipe") box.previousElementSibling.hidden = true;
      return;
    }
    if (table.classList.contains("bk-stack") || table.classList.contains("bk-hold")) return;
    if (!box.clientWidth || box.scrollWidth <= box.clientWidth + 2) return;
    var names = headings(table), rows = bodyRows(table);
    if (names && names.length > 2 && rows.length <= MOST_CARDS && isPlainGrid(table)) return stack(table, names, rows);
    table.classList.add("bk-hold");
    if (box.previousElementSibling && box.previousElementSibling.className === "bk-swipe") { box.previousElementSibling.hidden = false; return; }
    var hint = document.createElement("p");
    hint.className = "bk-swipe";
    hint.textContent = "Swipe the table sideways to see more columns.";
    box.parentNode.insertBefore(hint, box);
  }

  function fitAll() { document.querySelectorAll("main table").forEach(fit); }

  document.addEventListener("DOMContentLoaded", fitAll);
  window.addEventListener("load", fitAll);
  document.addEventListener("toggle", function (e) { e.target.querySelectorAll("table").forEach(fit); }, true); // a table in a closed section has no width yet
  if (PHONE.addEventListener) PHONE.addEventListener("change", fitAll);
})();
