import React, { useState } from "react";
import axios from "axios";

export default function App() {
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("admin123");
  const [token, setToken] = useState("");
  const [prompt, setPrompt] = useState("");
  const [sql, setSql] = useState("");
  const [result, setResult] = useState("");

  async function login() {
    try {
      const res = await axios.post("http://localhost:8080/auth/login", {
        email,
        password,
      });

      setToken(res.data.token);
      alert("Login successful!");
    } catch (err) {
      console.error(err);
      alert("Login failed");
    }
  }

  async function runQuery() {
    try {
      const res = await axios.post(
        "http://localhost:8080/api/sql/run",
        { userQuery: prompt },   // ⭐ FIXED
        { headers: { Authorization: `Bearer ${token}` } }
      );

      setSql(res.data.sql);
      setResult(JSON.stringify(res.data.data, null, 2));
    } catch (err) {
      console.error(err);
      alert("Error running query");
    }
  }

  return (
    <div style={{ padding: "50px" }}>
      <h1>NL → SQL Engine (Groq + JWT)</h1>

      {!token && (
        <div
          style={{
            border: "1px solid gray",
            padding: "20px",
            width: "350px",
            borderRadius: "8px",
          }}
        >
          <h2>Login</h2>

          <label>Email:</label>
          <input
            type="text"
            value={email}
            style={{ width: "100%", marginBottom: "10px" }}
            onChange={(e) => setEmail(e.target.value)}
          />

          <label>Password:</label>
          <input
            type="password"
            value={password}
            style={{ width: "100%", marginBottom: "10px" }}
            onChange={(e) => setPassword(e.target.value)}
          />

          <button onClick={login} style={{ width: "100%" }}>
            Login
          </button>
        </div>
      )}

      {token && (
        <>
          <textarea
            rows="3"
            placeholder="Ask something..."
            value={prompt}
            style={{ width: "500px" }}
            onChange={(e) => setPrompt(e.target.value)}
          />

          <br />
          <button onClick={runQuery}>Run Query</button>

          <h3>Generated SQL:</h3>
          <pre>{sql}</pre>

          <h3>Result:</h3>
          <pre>{result}</pre>
        </>
      )}
    </div>
  );
}