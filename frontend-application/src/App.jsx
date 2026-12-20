import React, { useEffect, useState } from "react";
import "./style.css";

export default function App() {
  const [data, setData] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchSensors() {
      try {
        const response = await fetch("/api/sensors");

        if (!response.ok) {
          throw new Error("API connection failed");
        }

        const records = await response.json();
        setData(records);
        setError("");
      } catch (err) {
        setError(err.message);
      }
    }

    fetchSensors();
    const timer = setInterval(fetchSensors, 5000);

    return () => clearInterval(timer);
  }, []);

  const latest = data[0];
  const critical = data.filter(
    item => item.status === "Critical"
  ).length;

  return (
    <div className="dashboard">

      <header>
        <h1>INDUSTRIAL MONITORING SYSTEM</h1>
        <p>Oil Refinery | Equipment Monitoring</p>
        <span className={error ? "critical" : "normal"}>
          {error ? "CONNECTION ERROR" :
            latest ? "SYSTEM ONLINE" : "CONNECTING"}
        </span>
      </header>

      {error && <div className="alert">{error}</div>}

      {latest && (
        <>
          <h2>Equipment: {latest.equipment_id}</h2>

          {latest.status === "Critical" && (
            <div className="alert">
              WARNING: Motor temperature exceeds 100°C
            </div>
          )}

          <div className="cards">

            <div className="card">
              <h3>Temperature</h3>
              <h2>{latest.temperature} °C</h2>
            </div>

            <div className="card">
              <h3>Pressure</h3>
              <h2>{latest.pressure}</h2>
            </div>

            <div className="card">
              <h3>Vibration</h3>
              <h2>{latest.vibration}</h2>
            </div>

            <div className="card">
              <h3>Equipment Status</h3>
              <h2 className={
                latest.status === "Critical"
                  ? "critical" : "normal"
              }>
                {latest.status}
              </h2>
            </div>

            <div className="card">
              <h3>Recent Sensor Records</h3>
              <h2>{data.length}</h2>
            </div>

            <div className="card">
              <h3>Recent Critical Readings</h3>
              <h2 className="critical">{critical}</h2>
            </div>

          </div>

          <h2>Live Sensor Data</h2>

          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>Equipment ID</th>
                  <th>Temperature</th>
                  <th>Pressure</th>
                  <th>Vibration</th>
                  <th>Status</th>
                  <th>Timestamp</th>
                </tr>
              </thead>

              <tbody>
                {data.map(item => (
                  <tr key={item.id}>
                    <td>{item.equipment_id}</td>
                    <td>{item.temperature} °C</td>
                    <td>{item.pressure}</td>
                    <td>{item.vibration}</td>
                    <td className={
                      item.status === "Critical"
                        ? "critical" : "normal"
                    }>
                      {item.status}
                    </td>
                    <td>
                      {new Date(item.timestamp)
                        .toLocaleString()}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}

    </div>
  );
}