// Minimal stand-ins for the Home Assistant frontend elements the cards rely
// on, so a card bundle can be rendered outside Home Assistant.
(function () {
  function define(tag, cls) { if (!customElements.get(tag)) customElements.define(tag, cls); }

  class HaIcon extends HTMLElement {
    static get observedAttributes() { return ["icon"]; }
    constructor() { super(); this.attachShadow({ mode: "open" }); this._icon = ""; }
    set icon(v) { this._icon = v || ""; this._render(); }
    get icon() { return this._icon; }
    attributeChangedCallback(_n, _o, v) { this._icon = v || ""; this._render(); }
    connectedCallback() { this._render(); }
    _render() {
      const name = String(this._icon || "").replace(/^mdi:/, "");
      const d = (window.MDI || {})[name] || "";
      this.shadowRoot.innerHTML =
        '<style>:host{display:inline-flex;align-items:center;justify-content:center;position:relative;vertical-align:middle;fill:currentcolor;' +
        'width:var(--mdc-icon-size,24px);height:var(--mdc-icon-size,24px)}svg{width:100%;height:100%;display:block;pointer-events:none}</style>' +
        '<svg viewBox="0 0 24 24" preserveAspectRatio="xMidYMid meet" focusable="false" role="img" aria-hidden="true"><path d="' + d + '"></path></svg>';
    }
  }
  define("ha-icon", HaIcon);

  class HaSvgIcon extends HTMLElement {
    constructor() { super(); this.attachShadow({ mode: "open" }); this._path = ""; }
    set path(v) { this._path = v || ""; this._render(); }
    get path() { return this._path; }
    connectedCallback() { this._render(); }
    _render() {
      this.shadowRoot.innerHTML =
        '<style>:host{display:inline-flex;align-items:center;justify-content:center;fill:currentcolor;width:var(--mdc-icon-size,24px);height:var(--mdc-icon-size,24px)}svg{width:100%;height:100%}</style>' +
        '<svg viewBox="0 0 24 24"><path d="' + this._path + '"></path></svg>';
    }
  }
  define("ha-svg-icon", HaSvgIcon);

  class HaStateIcon extends HaIcon {
    set stateObj(s) { this._state = s; this._pick(); }
    set hass(_h) {}
    _pick() {
      const a = (this._state && this._state.attributes) || {};
      if (!this._icon && a.icon) { this._icon = a.icon; this._render(); }
    }
  }
  define("ha-state-icon", HaStateIcon);

  class HaCard extends HTMLElement {
    static get observedAttributes() { return ["header"]; }
    constructor() { super(); this.attachShadow({ mode: "open" }); this._header = ""; }
    set header(v) { this._header = v || ""; this._render(); }
    get header() { return this._header; }
    attributeChangedCallback(_n, _o, v) { this._header = v || ""; this._render(); }
    connectedCallback() { this._render(); }
    _render() {
      this.shadowRoot.innerHTML =
        "<style>:host{display:block;position:relative;box-sizing:border-box;background:var(--ha-card-background,var(--card-background-color,#fff));" +
        "border-radius:var(--ha-card-border-radius,12px);border:var(--ha-card-border-width,1px) solid var(--ha-card-border-color,var(--divider-color,#e0e0e0));" +
        "color:var(--primary-text-color);transition:all .3s ease-out}" +
        ".card-header{color:var(--ha-card-header-color,var(--primary-text-color));font-family:var(--ha-card-header-font-family,inherit);font-size:var(--ha-card-header-font-size,24px);" +
        "letter-spacing:-0.012em;line-height:48px;padding:12px 16px 16px;display:block;margin-block:0;font-weight:400}</style>" +
        (this._header ? '<h1 class="card-header">' + this._header + "</h1>" : "") + "<slot></slot>";
    }
  }
  define("ha-card", HaCard);

  // Elements that only need to exist and show their children.
  ["ha-icon-button", "ha-button", "mwc-button", "ha-tooltip", "ha-chip", "ha-assist-chip", "ha-label", "ha-ripple", "ha-md-list", "ha-md-list-item", "ha-list-item", "ha-alert", "ha-expansion-panel", "ha-spinner", "ha-circular-progress", "ha-relative-time", "ha-switch"].forEach(function (tag) {
    define(tag, class extends HTMLElement {
      constructor() { super(); this.attachShadow({ mode: "open" }).innerHTML = "<style>:host{display:inline-flex;align-items:center}</style><slot></slot>"; }
    });
  });
})();
