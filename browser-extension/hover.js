(() => {
  const selector = "[data-leima-ref]";
  const closest = node => node instanceof Element ? node.closest(selector) : null;
  const labels = {
    valid: "✓ Leima · viitteen tiivisteet täsmäävät",
    invalid: "Leima · viite ei täsmää tai on puutteellinen",
    unavailable: "Leima · tarkistus ei onnistunut"
  };
  let active, badge, timer;
  let generation = 0;

  function reference(element) {
    const id = element.getAttribute("data-leima-ref");
    const script = document.getElementById(id);
    if (!script?.matches('script[type="application/json"]')) return null;
    try {
      const citation = JSON.parse(script.textContent);
      if (citation.type !== "LeimaCitationVerdict" || citation.schema_version !== "0.1"
          || citation.evidence?.nature !== "hash_commitment") return null;
      const { arweave_tx: tx, input_hash: input, verdict_hash: verdict } = citation.evidence;
      return { kind: "check-leima", tx, input, verdict };
    } catch { return null; }
  }

  function clear() {
    generation++;
    active = null;
    clearTimeout(timer);
    badge?.remove();
    badge = null;
  }

  function show(element, result) {
    badge = document.createElement("span");
    badge.setAttribute("role", "status");
    badge.textContent = labels[result] || labels.unavailable;
    badge.style.cssText = "all:initial;position:fixed;z-index:2147483647;pointer-events:none;" +
      "box-sizing:border-box;max-width:calc(100vw - 12px);padding:6px 10px;border-radius:6px;" +
      "font:500 14px/1.35 system-ui;color:white;background:" +
      (result === "valid" ? "#14643e" : "#40454c");
    document.documentElement.append(badge);
    const rect = element.getBoundingClientRect();
    const x = Math.max(6, Math.min(rect.left, innerWidth - badge.offsetWidth - 6));
    const y = rect.bottom + 5;
    badge.style.left = x + "px";
    badge.style.top = (y + badge.offsetHeight <= innerHeight ? y :
      Math.max(0, rect.top - badge.offsetHeight - 5)) + "px";
    timer = setTimeout(clear, 1800);
  }

  async function enter(event) {
    const element = closest(event.target);
    if (!element || element === active) return;
    clear();
    active = element;
    const ticket = generation;
    const message = reference(element);
    let result = "invalid";
    if (message) {
      try { result = await chrome.runtime.sendMessage(message); }
      catch { result = "unavailable"; }
    }
    if (ticket === generation && element.isConnected &&
        JSON.stringify(reference(element)) === JSON.stringify(message)) show(element, result);
  }

  function leave(event) {
    if (active && closest(event.target) === active && closest(event.relatedTarget) !== active) clear();
  }
  document.addEventListener("pointerover", enter, true);
  document.addEventListener("pointerout", leave, true);
  document.addEventListener("focusin", enter, true);
  document.addEventListener("focusout", leave, true);
  window.addEventListener("scroll", clear, true);
  window.addEventListener("blur", clear);
})();
