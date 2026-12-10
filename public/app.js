const input = document.querySelector("#message");
const send = document.querySelector("#send");
const count = document.querySelector("#count");
const error = document.querySelector("#error");
const results = document.querySelector("#results");

input.addEventListener("input", () => count.textContent = input.value.length + " / 3000");

send.addEventListener("click", async () => {
  const message = input.value.trim();
  error.textContent = "";
  if (message.length < 3) {
    error.textContent = "Please write a little more so I can respond meaningfully.";
    input.focus();
    return;
  }
  send.disabled = true;
  send.textContent = "Preparing your check-in…";
  results.hidden = true;
  try {
    const response = await fetch("/api/agent", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "The check-in could not be completed.");
    document.querySelector("#score").textContent = Math.round(data.metrics.stress_score) + " / 100";
    document.querySelector("#meter").style.width = data.metrics.stress_score + "%";
    const risk = document.querySelector("#risk");
    risk.textContent = data.metrics.probable_burnout ? "Higher stress signals" : "Check-in complete";
    risk.className = "risk " + (data.metrics.probable_burnout ? "higher" : "steady");
    document.querySelector("#reply").textContent = data.reply;
    results.hidden = false;
    results.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (err) {
    error.textContent = err.message || "Unable to reach the server. Please try again.";
  } finally {
    send.disabled = false;
    send.innerHTML = 'Get a check-in <span>→</span>';
  }
});
