document.getElementById('checkBtn').addEventListener('click', async () => {
  const url = document.getElementById('urlInput').value.trim();
  const resultBox = document.getElementById('result');
  const resultText = document.getElementById('resultText');

  if (!url) {
    resultText.textContent = "⚠️ Please enter a URL!";
    resultBox.classList.remove("hidden");
    return;
  }

  resultText.textContent = "⏳ Checking...";
  resultBox.classList.remove("hidden");

  try {
    const response = await fetch('http://127.0.0.1:8000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url })
    });

    if (!response.ok) throw new Error("Backend not responding");

    const data = await response.json();
    const result = data.prediction || "Unknown";

    resultText.textContent = result === "phishing"
      ? "🚨 This website is likely a phishing site!"
      : "✅ This website appears to be safe.";

    resultBox.style.borderLeftColor = result === "phishing" ? "#e74c3c" : "#2ecc71";

  } catch (error) {
    console.error(error);
    resultText.textContent = "❌ Unable to connect to the backend. Please ensure FastAPI is running.";
  }
});
