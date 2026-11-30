// Demo data for the Maintenance Hub card: an invented house, no real device.
(function () {
  const today = new Date("2026-11-30T09:00:00+01:00");
  const states = {}, entities = {}, devices = {};
  let n = 0;
  function device(id, name, model) { devices[id] = { id, name, model: model || "", name_by_user: null, via_device_id: null }; }
  function task(dev, loc, key, label, unit, value, interval, left, extra) {
    const id = "sensor.entretien_" + (++n);
    const due = new Date(today.getTime() + left * 86400000);
    states[id] = {
      entity_id: id, state: due.toISOString(),
      attributes: Object.assign({
        maint_role: "maint_" + key, task_key: key, frequency_unit: unit, frequency_value: value, anchor: null,
        interval_days: interval, days_left: left, overdue: left < 0,
        last_reset: new Date(due.getTime() - interval * 86400000).toISOString(), notify: true, regulatory: false,
        location_id: loc[0], location_name: loc[1], friendly_name: devices[dev].name + " " + label, device_class: "timestamp",
      }, extra || {}),
    };
    entities[id] = { entity_id: id, device_id: dev, platform: "maintenance_hub" };
  }
  const maison = ["loc_maison", "Maison"], piscine = ["loc_piscine", "Piscine"];
  device("d_clim", "Climatisation séjour", "Split mural");
  device("d_chaud", "Chaudière", "Gaz à condensation");
  device("d_fumee", "Détecteurs de fumée");
  device("d_pompe", "Pompe de filtration");
  device("d_elec", "Électrolyseur");
  device("d_pac", "Pompe à chaleur piscine");
  task("d_clim", maison, "clean_filters", "Nettoyer les filtres", "months", 2, 61, 4, { icon: "mdi:air-filter" });
  task("d_clim", maison, "annual_service", "Entretien annuel", "years", 1, 365, 136, { icon: "mdi:wrench-clock", regulatory: true, anchor: "04-15" });
  task("d_chaud", maison, "boiler_service", "Entretien annuel", "years", 1, 365, 12, { icon: "mdi:water-boiler", regulatory: true, anchor: "12-12" });
  task("d_chaud", maison, "purge_radiators", "Purger les radiateurs", "years", 1, 365, 290, { icon: "mdi:radiator" });
  task("d_fumee", maison, "test_detectors", "Tester les détecteurs", "months", 1, 30, -3, { icon: "mdi:smoke-detector" });
  task("d_pompe", piscine, "clean_prefilter", "Nettoyer le préfiltre", "weeks", 2, 14, 9, { icon: "mdi:filter" });
  task("d_elec", piscine, "clean_cell", "Nettoyer la cellule", "months", 3, 91, 41, { icon: "mdi:flash" });
  task("d_pac", piscine, "winterize", "Hivernage", "years", 1, 365, 319, { icon: "mdi:snowflake", anchor: "10-15" });
  task("d_pac", piscine, "clean_evaporator", "Nettoyer l'évaporateur", "months", 6, 182, 75, { icon: "mdi:hvac" });

  window.__config = { type: "custom:maintenance-hub-card", title: "Entretien", include_reef: false };
  window.__hass = {
    language: "fr", locale: { language: "fr", number_format: "language", time_format: "24" },
    states, entities, devices, areas: {}, user: { is_admin: true, name: "Démo" }, themes: { darkMode: false },
    callService: async () => ({}), callWS: async () => ({}), callApi: async () => ({}),
    connection: { subscribeEvents: async () => () => {}, subscribeMessage: async () => () => {}, sendMessagePromise: async () => ({}) },
    localize: (k) => k, formatEntityState: (s) => s.state, formatEntityAttributeValue: (s, a) => String(s.attributes[a]),
  };
})();
