const express = require("express");
const path = require("path");

const app = express();
const PORT = process.env.PORT || 3000;
const BACKEND_URL = process.env.BACKEND_URL || "http://127.0.0.1:5000";

app.use(express.static(path.join(__dirname, "public")));

// Proxy routes: browser -> Express -> Flask
app.get("/api/hello", async (req, res) => {
  try {
    const r = await fetch(`${BACKEND_URL}/api/hello`);
    res.json(await r.json());
  } catch (err) {
    res.status(502).json({ error: "Backend not reachable" });
  }
});

app.get("/api/students", async (req, res) => {
  try {
    const r = await fetch(`${BACKEND_URL}/api/students`);
    res.json(await r.json());
  } catch (err) {
    res.status(502).json({ error: "Backend not reachable" });
  }
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Express frontend running on http://localhost:${PORT}`);
  console.log(`Using Flask backend at ${BACKEND_URL}`);
});
