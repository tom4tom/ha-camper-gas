// Prüft das mitgelieferte Dashboard. Aufruf: node tests/test_dashboard.mjs
import assert from "node:assert";
import fs from "node:fs";

const quelle = new URL("../custom_components/camper_gas/frontend/dashboard.js", import.meta.url);
const modul = await import("data:text/javascript;base64," + fs.readFileSync(quelle).toString("base64"));

const entities = {}, states = {};
const KEYS = ["fill_level", "content", "tank_level", "reading_quality", "temperature", "battery"];
for (const g of ["a", "b"]) {
  for (const k of KEYS) {
    const entity_id = `sensor.${g}_${k}`;
    entities[entity_id] = { entity_id, platform: "camper_gas", translation_key: k, device_id: g };
    states[entity_id] = { attributes: { friendly_name: `Flasche ${g} ${k}` } };
  }
}
// Die Kern-Integration Mopeka darf nicht auftauchen
entities["sensor.fremd"] = { entity_id: "sensor.fremd", platform: "mopeka", translation_key: "content" };
const devices = { a: { name: "Flasche a" }, b: { name: "Flasche b" } };

const d = modul.baueDashboard({ language: "de", entities, states, devices });
const abschnitte = d.views[0].sections;
assert.strictEqual(abschnitte.length, 3); // zwei Flaschen und Hinweis
assert.strictEqual(abschnitte[0].cards[0].heading, "Flasche a");
assert.strictEqual(abschnitte[0].cards[1].type, "gauge");
assert.strictEqual(abschnitte[0].cards[2].entities.length, 5);
const text = JSON.stringify(d);
assert(!text.includes("sensor.fremd"));
assert(text.includes('"name":"content"') && !text.includes('"name":"Flasche'), "Vorsatz noch da");

const leer = modul.baueDashboard({ language: "de", entities: {} });
assert(JSON.stringify(leer).includes("Keine Entitäten"));

// Anmeldung: Die Oberfläche ersetzt nach dem Laden der Datei die Element-Verwaltung
const verwaltung = () => {
  const liste = new Map();
  return { get: (n) => liste.get(n), define: (n, k) => { assert(!liste.has(n)); liste.set(n, k); } };
};
globalThis.window = { customElements: verwaltung(), HTMLElement: class {} };
await import("data:text/javascript;base64," + Buffer.concat([fs.readFileSync(quelle), Buffer.from("\n//2")]).toString("base64"));
const TAG = "ll-strategy-dashboard-camper-gas";
assert(window.customElements.get(TAG), "erste Anmeldung fehlt");
window.customElements = verwaltung();
await new Promise((r) => setTimeout(r, 350));
assert(window.customElements.get(TAG), "nach dem Austausch nicht angemeldet");
console.log("Dashboard-Tests ok");
process.exit(0);
