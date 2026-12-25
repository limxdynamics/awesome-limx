/*
 * Client-side search for the generated Awesome LimX gallery.
 *
 * This file is inlined into docs/index.html by scripts/build_gallery.py and
 * is also imported by scripts/test_search.mjs.
 *
 * Search runs entirely in the browser. Instead of matching the raw query as
 * a literal substring, normalize both sides (case, width, punctuation) and
 * expand known concepts (e.g. stair / stairs / staircase / 楼梯 / 台阶).
 * A query is the AND of its concept groups and remaining literal terms.
 */
(function (root, factory) {
  "use strict";
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.AwesomeSearch = factory();
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  // One inner array is one concept. Any alias in a query satisfies the same
  // concept in an item's searchable text. Keep variants here rather than
  // special-casing entry IDs so new stair projects inherit the behaviour.
  var CONCEPTS = [
    [
      "楼梯", "楼梯间", "台阶", "阶梯", "梯级", "階梯", "階段",
      "爬楼", "爬楼梯", "上楼梯", "下楼梯", "上下楼", "上下楼梯",
      "登塔", "登高",
      "stair", "stairs", "staircase", "staircases", "stairway", "stairways",
      "stair climbing", "stair-climbing", "stair climb", "stairs climb",
      "stairs climbing", "climbing stairs", "climb stairs", "climbed stairs",
      "climbing the stairs", "climb the stairs", "upstairs", "downstairs",
      "climb", "climbs", "climbed", "climbing",
      "계단"
    ]
  ];

  function normalize(value) {
    return String(value == null ? "" : value)
      .replace(/<[^>]+>/g, " ")
      .normalize("NFKC")
      .toLowerCase()
      .replace(/[^\p{L}\p{N}+#]+/gu, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  var GROUP_FORMS = CONCEPTS.map(function (group) {
    return group.map(normalize).filter(Boolean);
  });
  var ALIASES = [];
  GROUP_FORMS.forEach(function (group, index) {
    group.forEach(function (alias) {
      ALIASES.push({ index: index, text: alias });
    });
  });
  // Longest first so "staircase" and "climbing stairs" are consumed before
  // their shorter alternatives.
  ALIASES.sort(function (a, b) { return b.text.length - a.text.length; });

  function isWordBoundary(text, start, end) {
    return (start === 0 || text.charAt(start - 1) === " ") &&
      (end === text.length || text.charAt(end) === " ");
  }

  function parseQuery(query) {
    var rest = normalize(query);
    var groups = [];
    ALIASES.forEach(function (alias) {
      var start = rest.indexOf(alias.text);
      while (start >= 0) {
        var end = start + alias.text.length;
        // Do not pull aliases out of the middle of English words: "faststair"
        // is a project name, not the words "fast stair".
        if (!/^[\x00-\x7F]+$/.test(alias.text) || isWordBoundary(rest, start, end)) {
          rest = rest.slice(0, start) + " " + rest.slice(end);
          if (groups.indexOf(alias.index) < 0) groups.push(alias.index);
          start = rest.indexOf(alias.text);
        } else {
          start = rest.indexOf(alias.text, start + 1);
        }
      }
    });
    return { groups: groups, terms: rest.split(/\s+/).filter(Boolean) };
  }

  // Index every localization, not just the current one. A Chinese visitor
  // can search an English paper title and vice versa. Also index the section,
  // type and feature labels so "楼梯 视频" and "楼梯 导航" behave as expected.
  function hay(item, data) {
    var parts = [];
    Object.keys(item.t || {}).forEach(function (lang) {
      var t = item.t[lang] || {};
      parts.push(t.name, t.desc, t.author, t.sub, t.type, t.sim);
    });
    var sections = data && data.sections;
    if (sections) {
      Object.keys(sections).forEach(function (lang) {
        if (sections[lang] && sections[lang][item.section]) parts.push(sections[lang][item.section]);
      });
    }
    parts.push((item.robots || []).join(" "), item.year || "", item.type || "");
    if (item.video) parts.push("video", "视频", "動画", "영상", "With video", "有视频", "動画あり", "영상 있음");
    if (item.sim) parts.push("sim", "simulation", "仿真", "シミュレーション", "시뮬레이션");
    return normalize(parts.join(" "));
  }

  function matches(item, query, data) {
    var parsed = parseQuery(query);
    if (!parsed.groups.length && !parsed.terms.length) return true;
    var h = hay(item, data);
    for (var i = 0; i < parsed.groups.length; i++) {
      var forms = GROUP_FORMS[parsed.groups[i]];
      var found = false;
      for (var j = 0; j < forms.length; j++) {
        if (h.indexOf(forms[j]) >= 0) { found = true; break; }
      }
      if (!found) return false;
    }
    for (var k = 0; k < parsed.terms.length; k++) {
      if (h.indexOf(parsed.terms[k]) < 0) return false;
    }
    return true;
  }

  return { concepts: CONCEPTS, normalize: normalize, parseQuery: parseQuery, hay: hay, matches: matches };
});
