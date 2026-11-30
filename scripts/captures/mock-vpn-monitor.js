// Demo data for the VPN Monitor card: invented peers, documentation-range
// addresses (RFC 5737 / RFC 1918), no real endpoint.
(function () {
  const SERVER = "entry_demo";
  const now = Date.now();
  const ago = (s) => new Date(now - s * 1000).toISOString();
  const rows = [
    ["sensor.vpn_connected", "3", { key: "connected_peers" }, "dev_hub"],
    ["sensor.vpn_total", "5", { key: "total_peers" }, "dev_hub"],
    ["button.vpn_refresh", "unknown", { key: "refresh" }, "dev_hub"],
    ["switch.wg0", "on", { key: "tunnel", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_cp", "3", { key: "connected_peers", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_tp", "5", { key: "total_peers", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_rx", "18.42", { key: "data_received", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_tx", "63.07", { key: "data_sent", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_dl", "0.84", { key: "download_speed", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_ul", "3.2", { key: "upload_speed", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_addr", "10.8.0.1/24", { key: "address", tunnel: "wg0" }, "dev_wg0"],
    ["sensor.wg0_port", "51820", { key: "listen_port", tunnel: "wg0" }, "dev_wg0"],
  ];
  function peer(id, pk, on, hs, rx, tx, endpoint, ip, access) {
    const d = "dev_" + id;
    const a = { tunnel: "wg0", peer: pk };
    rows.push(["binary_sensor." + id, on ? "on" : "off", { key: "connected", ...a }, d]);
    rows.push(["sensor." + id + "_hs", hs === null ? "unknown" : ago(hs), { key: "latest_handshake", ...a }, d]);
    rows.push(["sensor." + id + "_rx", String(rx), { key: "data_received", ...a }, d]);
    rows.push(["sensor." + id + "_tx", String(tx), { key: "data_sent", ...a }, d]);
    rows.push(["sensor." + id + "_ep", endpoint || "unknown", { key: "endpoint", ...a }, d]);
    rows.push(["sensor." + id + "_ip", ip, { key: "address", ...a }, d]);
    rows.push(["switch." + id + "_access", access ? "on" : "off", { key: "access", ...a }, d]);
  }
  peer("telephone", "PK1", true, 37, 1.25, 9.8, "203.0.113.24:51413", "10.8.0.2/32", true);
  peer("portable", "PK2", true, 96, 12.6, 41.3, "198.51.100.7:40122", "10.8.0.3/32", true);
  peer("nas_distant", "PK3", true, 141, 4.52, 11.9, "192.0.2.60:51820", "10.8.0.4/32", true);
  peer("tablette", "PK4", false, 3 * 86400 + 4000, 0.05, 0.07, "", "10.8.0.5/32", true);
  peer("ancien_pc", "PK5", false, null, 0, 0, "", "10.8.0.6/32", false);

  const names = { dev_hub: "VPN maison", dev_wg0: "wg0", dev_telephone: "Téléphone", dev_portable: "Portable",
    dev_nas_distant: "NAS distant", dev_tablette: "Tablette", dev_ancien_pc: "Ancien PC" };
  const stamp = new Date(now).toISOString();
  window.__config = { type: "custom:vpn-monitor-card", server: SERVER, show_restricted: true, show_details: true,
    default_state: "expanded", show_controls: true };
  window.__hass = {
    language: "fr", locale: { language: "fr" }, user: { is_admin: true },
    states: Object.fromEntries(rows.map(([id, state, attrs]) => [id, { entity_id: id, state, attributes: { ...attrs, server: SERVER }, last_changed: stamp, last_updated: stamp }])),
    entities: Object.fromEntries(rows.map(([id, , , d]) => [id, { entity_id: id, platform: "vpn_monitor", device_id: d }])),
    devices: Object.fromEntries(Object.entries(names).map(([id, name]) => [id, { id, name, name_by_user: null }])),
    callService: async () => ({}),
  };
})();
