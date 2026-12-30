/*
 * Baltic ML demo widget. Vanilla ES module, no build step, no dependencies.
 *
 *   import { createWidget } from "./widget.js";
 *   createWidget(document.querySelector("#demo"));
 *
 * Everything runs on the visitor's device; nothing the visitor types leaves the page. Pure
 * helpers are exported and unit-tested in widget.test.js; anything the widget reimplements
 * from the Python side has a parity test against fixtures the export writes.
 */

/** @typedef {{ artifactUrl: string }} WidgetOptions */
/** @typedef {{ element: HTMLElement, options: WidgetOptions }} Widget */

/** Where the widget looks for its files unless told otherwise. @type {WidgetOptions} */
export const DEFAULTS = {
  artifactUrl: "./model.json",
};

/**
 * Mount the widget into `root`, replacing its children.
 * @param {HTMLElement} root
 * @param {Partial<WidgetOptions>} [options]
 * @returns {Widget}
 */
export function createWidget(root, options = {}) {
  const opts = { ...DEFAULTS, ...options };
  const notice = document.createElement("p");
  notice.className = "notice";
  notice.textContent = `Loading ${opts.artifactUrl}…`;
  root.replaceChildren(notice);
  return { element: root, options: opts };
}
