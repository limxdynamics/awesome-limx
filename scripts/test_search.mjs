import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const require = createRequire(import.meta.url);
const Search = require("./gallery_search.js");
const html = fs.readFileSync(path.join(root, "docs", "index.html"), "utf8");
const dataMatch = html.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/);
assert.ok(dataMatch, "the generated gallery data must be present");
const data = JSON.parse(dataMatch[1]);
const ids = (query) => data.items.filter((item) => Search.matches(item, query, data)).map((item) => item.id);
const sameIds = (query, expected) => assert.deepEqual(new Set(ids(query)), new Set(expected), query);

// The generated page must actually use the shared search module.
assert.ok(html.includes("window.AwesomeSearch.matches"), "gallery must call the search module");
assert.ok(html.includes("window.AwesomeSearch.score(b, st.q, D)"), "gallery must rank matches by relevance");
assert.ok(html.includes("function parseQuery(query)"), "gallery must inline gallery_search.js");
assert.ok(!html.includes("/*GALLERY_SEARCH*/"), "search placeholder must be replaced");

const stairs = [
  "faststair",
  "reference-guided-stair-climbing",
  "ctbc",
  "him-pim-isaac-lab",
  "tron1-multi-floor-navigation",
  "3d-navigation-with-pct-planner",
  "bipedal_locomotion_isaaclab",
  "canton-tower-robot-climbing-challenge",
  "tgi-on-eden",
  "tron2a-perceptive-deploy",
];
assert.ok(stairs.every((id) => data.items.some((item) => item.id === id)), "stair projects changed: update expectations");

// Natural Chinese and English queries should reach the same concept.
for (const query of [
  "楼梯", "台阶", "阶梯", "爬楼梯", "上楼梯", "登塔", "登高", "階段", "계단",
  "stair", "STAIR", "stairs", "staircase", "stair climbing", "climbing stairs",
  "climb stairs", "stair-climbing", "  stairs  ",
]) sameIds(query, stairs);

// Query words are ANDed; metadata labels are searchable too.
sameIds("楼梯 视频", ["faststair", "ctbc"]);
sameIds("楼梯 导航", ["3d-navigation-with-pct-planner", "tron1-multi-floor-navigation"]);
sameIds("楼梯视频", ["faststair", "ctbc"]);
sameIds("楼梯导航", ["3d-navigation-with-pct-planner", "tron1-multi-floor-navigation"]);
sameIds("楼梯 2025", data.items.filter((item) => item.year === 2025 && stairs.includes(item.id)).map((item) => item.id));
assert.ok(data.items.filter((item) => item.type === "paper").every((item) => ids("论文").includes(item.id)));
assert.deepEqual(ids("no-such-keyword-xyz"), []);
assert.equal(ids("").length, data.items.length);
// A project name containing "stair" as a substring must not hang or be
// swallowed by the word-level synonym expansion.
assert.ok(ids("faststair").includes("faststair"));

// Curated concepts should make Chinese and English wording agree.
for (const [zh, en] of [
  ["轮足", "wheel-foot"], ["人形", "humanoid"], ["遥操作", "teleop"], ["抓取", "grasp"],
  ["强化学习", "reinforcement learning"], ["模仿学习", "imitation learning"],
  ["动作重定向", "retargeting"], ["全身控制", "whole-body control"],
  ["仿真", "simulation"], ["数据集", "dataset"],
]) {
  assert.ok(ids(zh).length > 0, `${zh} should have results`);
  sameIds(en, ids(zh));
}

// One-character typos recover stair aliases and ordinary words.
sameIds("stiar", stairs);
sameIds("stairss", stairs);
assert.ok(ids("robto").length > 0);
assert.ok(ids("navgation").length > 0);

// ASCII terms match whole words, not substrings: sim != simple.
const sample = { t: { en: { name: "Simple", desc: "", author: "", sub: "", type: "", sim: "" } }, robots: [], year: 0 };
assert.equal(Search.matches(sample, "sim", { sections: { en: [] } }), false);

// A title match outranks a description-only match.
assert.ok(Search.score(data.items.find((item) => item.id === "reference-guided-stair-climbing"), "楼梯", data) >
  Search.score(data.items.find((item) => item.id === "ctbc"), "楼梯", data));

console.log(`search tests passed (${data.items.length} items, ${stairs.length} stair projects)`);
