import assert from "node:assert/strict";
import { test } from "node:test";

import { DEFAULTS } from "./widget.js";

test("defaults name the artefact next to the widget", () => {
  assert.equal(DEFAULTS.artifactUrl, "./model.json");
});
