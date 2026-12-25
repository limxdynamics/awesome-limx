/*
 * Client-side search for the generated Awesome LimX gallery.
 *
 * This file is inlined into docs/index.html by scripts/build_gallery.py and
 * is also imported by scripts/test_search.mjs.
 *
 * Search runs entirely in the browser. It normalizes both sides (case, width,
 * punctuation), expands curated robotics synonyms, matches English on word
 * boundaries, accepts one-character typos, and scores results by where the
 * match occurred (title, author, description).
 */
(function (root, factory) {
  "use strict";
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.AwesomeSearch = factory();
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  // One inner array is one concept. Any alias in a query satisfies the same
  // concept in an item's searchable text. Keep variants here rather than
  // special-casing entry IDs so new projects inherit the behaviour.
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
    ],
    [
      "轮足", "轮式", "轮腿", "轮足式",
      "wheel-foot", "wheel foot", "wheel-footed", "wheel-legged", "wheel legged",
      "wheeled-legged", "wheeled legged", "wheeled biped", "wheeled bipeds", "wheeled bipedal"
    ],
    ["人形", "humanoid", "humanoids"],
    ["四足", "quadruped", "quadrupeds"],
    ["遥操作", "遥操", "teleop", "teleops", "teleoperation", "teleoperations", "teleoperated", "teleoperate"],
    ["抓取", "抓放", "抓持", "夹取", "grasp", "grasps", "grasping", "grasped", "grasper", "pick and place", "pick-and-place"],
    ["强化学习", "reinforcement learning"],
    ["模仿学习", "imitation learning", "imitation"],
    ["动作重定向", "motion retargeting", "retargeting", "retarget"],
    ["全身控制", "full-body control", "whole-body control", "whole body control", "whole-body", "whole body"],
    ["数据集", "dataset", "datasets"],
    ["仿真", "simulation", "simulations", "simulator", "simulated", "sim"]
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

  function isAscii(text) { return /^[\x00-\x7F]+$/.test(text); }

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
  var FUZZY_ALIASES = ALIASES.filter(function (alias) {
    return isAscii(alias.text) && alias.text.indexOf(" ") < 0 && alias.text.length >= 5;
  });

  function isWordBoundary(text, start, end) {
    return (start === 0 || text.charAt(start - 1) === " ") &&
      (end === text.length || text.charAt(end) === " ");
  }

  // ASCII terms must match a whole word: searching "sim" should not match
  // "simple". Chinese/Japanese/Korean terms have no spaces and stay substring.
  function hasTerm(text, term) {
    if (!isAscii(term)) return text.indexOf(term) >= 0;
    return (" " + text + " ").indexOf(" " + term + " ") >= 0;
  }

  // True for one substitution, one insertion/deletion, or one adjacent
  // transposition. Used only for words of five characters or more.
  function nearWord(a, b) {
    if (a === b) return true;
    if (Math.abs(a.length - b.length) > 1) return false;
    if (a.length === b.length) {
      var diff = [];
      for (var i = 0; i < a.length; i++) if (a.charAt(i) !== b.charAt(i)) diff.push(i);
      if (diff.length === 1) return true;
      return diff.length === 2 && diff[1] === diff[0] + 1 &&
        a.charAt(diff[0]) === b.charAt(diff[1]) && a.charAt(diff[1]) === b.charAt(diff[0]);
    }
    var longer = a.length > b.length ? a : b, shorter = a.length > b.length ? b : a;
    var li = 0, si = 0, skipped = 0;
    while (li < longer.length && si < shorter.length) {
      if (longer.charAt(li) === shorter.charAt(si)) { li++; si++; continue; }
      skipped++; li++;
      if (skipped > 1) return false;
    }
    return true;
  }

  function hasTypo(text, term) {
    if (!isAscii(term) || term.length < 5) return false;
    var words = text.split(" ");
    for (var i = 0; i < words.length; i++) {
      if (words[i].length >= 4 && nearWord(words[i], term)) return true;
    }
    return false;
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
        if (!isAscii(alias.text) || isWordBoundary(rest, start, end)) {
          rest = rest.slice(0, start) + " " + rest.slice(end);
          if (groups.indexOf(alias.index) < 0) groups.push(alias.index);
          start = rest.indexOf(alias.text);
        } else {
          start = rest.indexOf(alias.text, start + 1);
        }
      }
    });
    var terms = [];
    rest.split(/\s+/).filter(Boolean).forEach(function (term) {
      var fuzzy = null;
      if (isAscii(term) && term.length >= 5) {
        for (var i = 0; i < FUZZY_ALIASES.length; i++) {
          if (nearWord(term, FUZZY_ALIASES[i].text)) { fuzzy = FUZZY_ALIASES[i].index; break; }
        }
      }
      if (fuzzy === null) terms.push(term);
      else if (groups.indexOf(fuzzy) < 0) groups.push(fuzzy);
    });
    return { groups: groups, terms: terms };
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

  function matchesParsed(parsed, text) {
    for (var i = 0; i < parsed.groups.length; i++) {
      var forms = GROUP_FORMS[parsed.groups[i]];
      var found = false;
      for (var j = 0; j < forms.length; j++) if (hasTerm(text, forms[j])) { found = true; break; }
      if (!found) return false;
    }
    for (var k = 0; k < parsed.terms.length; k++) {
      if (!hasTerm(text, parsed.terms[k]) && !hasTypo(text, parsed.terms[k])) return false;
    }
    return true;
  }

  function matches(item, query, data) {
    var parsed = parseQuery(query);
    if (!parsed.groups.length && !parsed.terms.length) return true;
    return matchesParsed(parsed, hay(item, data));
  }

  function score(item, query, data) {
    if (!matches(item, query, data)) return -1;
    var parsed = parseQuery(query);
    var text = hay(item, data);
    var names = normalize(Object.keys(item.t || {}).map(function (lang) { return item.t[lang].name; }).join(" "));
    var authors = normalize(Object.keys(item.t || {}).map(function (lang) { return item.t[lang].author; }).join(" "));
    var normalizedQuery = normalize(query);
    var result = 0;
    if (normalizedQuery && hasTerm(names, normalizedQuery)) result += 100;
    else if (normalizedQuery && hasTerm(text, normalizedQuery)) result += 20;
    parsed.groups.forEach(function (index) {
      if (GROUP_FORMS[index].some(function (form) { return hasTerm(names, form); })) result += 60;
      else result += 10;
    });
    parsed.terms.forEach(function (term) {
      if (hasTerm(names, term)) result += 40;
      else if (hasTerm(authors, term)) result += 20;
      else result += 5;
    });
    return result;
  }

  return {
    concepts: CONCEPTS, normalize: normalize, parseQuery: parseQuery, hay: hay,
    matches: matches, score: score
  };
});
