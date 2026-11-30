// Demo data for the Host Agent card: an invented backup server.
(function () {
  const N = "serveur_demo";
  const now = Date.now();
  const iso = (ms) => new Date(now - ms).toISOString();
  const H = 3600e3, D = 86400e3;
  const states = {};
  function put(id, state, attributes) {
    states[id] = { entity_id: id, state: String(state), attributes: attributes || {}, last_changed: iso(0), last_updated: iso(0) };
  }
  const fsIssue = { id: "fs_srv_used", subject: "/srv/sauvegardes", code: "filesystem_used_high", severity: "warning",
    message: "/srv/sauvegardes : 86 % utilisés (seuil 85 %)" };

  put(`binary_sensor.${N}_problem`, "on", { kind: "host", severity: "warning", issues: [fsIssue], friendly_name: "Serveur de sauvegarde" });
  put(`sensor.${N}_last_update`, iso(40e3), {});
  put(`sensor.${N}_agent_version`, "0.9.0", {});
  put(`button.${N}_refresh`, "unknown", {});

  put(`binary_sensor.${N}_system`, "off", { kind: "system", cpu_count: 4, ntp_synchronized: true, friendly_name: "Système" });
  put(`sensor.${N}_system_cpu_temperature`, 47, {});
  put(`sensor.${N}_system_load`, 0.62, {});
  put(`sensor.${N}_system_memory`, 38, {});
  put(`sensor.${N}_system_boot`, iso(21 * D), {});

  put(`binary_sensor.${N}_updates`, "off", { kind: "updates", friendly_name: "Mises à jour" });
  put(`sensor.${N}_updates_pending`, 4, {}); put(`sensor.${N}_updates_security`, 0, {});
  put(`binary_sensor.${N}_services`, "off", { kind: "services", friendly_name: "Services" });
  put(`sensor.${N}_services_failed`, 0, {});
  put(`binary_sensor.${N}_kernel`, "off", { kind: "kernel", window_hours: 24, friendly_name: "Noyau" });
  put(`sensor.${N}_kernel_errors`, 0, {});

  function disk(key, model, device, bytes, hours, temp, testAge) {
    put(`binary_sensor.${N}_disk_${key}`, "off", { kind: "disk", model, device, capacity_bytes: bytes, power_on_hours: hours,
      selftest_supported: true, friendly_name: model });
    put(`sensor.${N}_disk_${key}_temperature`, temp, {});
    put(`sensor.${N}_disk_${key}_selftest_age`, testAge, {});
  }
  disk("nvme0", "Samsung SSD 980 500GB", "/dev/nvme0n1", 500e9, 9120, 41, 30);
  disk("sda", "WDC WD40EFAX-68JH4N1", "/dev/sda", 4e12, 21873, 34, 30);
  disk("sdb", "WDC WD40EFAX-68JH4N1", "/dev/sdb", 4e12, 21869, 35, 30);

  function fs(key, mountpoint, used, free, on) {
    put(`binary_sensor.${N}_fs_${key}`, on ? "on" : "off", { kind: "filesystem", mountpoint, mounted: true, free_bytes: free,
      warning_pct: 85, critical_pct: 95, severity: "warning", issues: on ? [fsIssue] : [], friendly_name: mountpoint });
    put(`sensor.${N}_fs_${key}_used_pct`, used, {});
  }
  fs("root", "/", 41, 268e9, false);
  fs("srv", "/srv/sauvegardes", 86, 512e9, true);

  function history(marks) {
    return marks.split("").map((c, i) => ({
      date: new Date(now - (marks.length - 1 - i) * D).toISOString().slice(0, 10),
      status: { s: "success", w: "warning", f: "failed", n: null }[c],
    }));
  }
  function vault(key, name, files, bytes, marks) {
    put(`binary_sensor.${N}_vault_${key}`, "off", { kind: "vault", vault: name, last_success: iso(7 * H),
      last_stats: { files, size_bytes: bytes }, history: history(marks), friendly_name: name });
  }
  vault("maison", "maison", 184213, 38.2e9, "ssssssssssssss");
  vault("photos", "photos", 96840, 412e9, "ssssssssfsssss");
  vault("domotique", "domotique", 23117, 6.4e9, "sssswsssssssss");

  put(`binary_sensor.${N}_job_rsync`, "off", { kind: "job", job: "rsync vers le site distant", last_success: iso(9 * H), friendly_name: "rsync" });
  put(`binary_sensor.${N}_job_export`, "off", { kind: "job", job: "export de la base", last_success: iso(31 * H), friendly_name: "export" });

  window.__config = { type: "custom:host-agent-card", node_id: N, title: "Serveur de sauvegarde" };
  window.__hass = {
    language: "fr", locale: { language: "fr", number_format: "language" }, user: { is_admin: true },
    states, entities: {}, devices: {}, callService: async () => ({}), callWS: async () => ({}),
    connection: { subscribeEvents: async () => () => {}, subscribeMessage: async () => () => {} },
  };
})();
