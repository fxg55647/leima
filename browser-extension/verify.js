// Only the three reference identifiers cross from the page to the worker.
const hash = /^[a-f0-9]{64}$/;
const digest = value => typeof value === "string" && value.length === 64 && hash.test(value);

async function verify({ tx, input, verdict }) {
  if (typeof tx !== "string" || tx.length !== 43 || !/^[A-Za-z0-9_-]+$/.test(tx)
      || !digest(input) || !digest(verdict)) return "invalid";

  const response = await fetch("https://gateway.irys.xyz/" + tx, {
    credentials: "omit", redirect: "error", referrerPolicy: "no-referrer",
    signal: AbortSignal.timeout(6000)
  });
  if (!response.ok) return "unavailable";
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let text = "";
  let size = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.length;
    if (size > 1024 * 1024) {
      await reader.cancel();
      return "invalid";
    }
    text += decoder.decode(value, { stream: true });
  }
  let manifest;
  try { manifest = JSON.parse(text + decoder.decode()); }
  catch { return "invalid"; }
  if (manifest?.stamp_format_version !== 2 || typeof manifest.source_file !== "string"
      || !/^source\.[a-zA-Z0-9]+$/.test(manifest.source_file)) return "invalid";
  const files = manifest.files;
  if (!files || !["pdf", "json", "html", "txt"].every(ext =>
    /^sha256:[a-f0-9]{64}$/.test(files["verdict." + ext]))) return "invalid";
  return files[manifest.source_file] === "sha256:" + input
    && files["verdict.pdf"] === "sha256:" + verdict ? "valid" : "invalid";
}

chrome.runtime.onMessage.addListener((message, sender, reply) => {
  if (message?.kind !== "check-leima" || !sender.tab) return;
  verify(message).then(reply, () => reply("unavailable"));
  return true;
});
