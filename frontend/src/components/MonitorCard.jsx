import { Link } from "react-router-dom";
import api from "../api/client";

function MonitorCard({ monitor, refresh }) {
  const runCheck = () => {
    api.post(`/checks/run/${monitor.id}`).then(refresh);
  };

  const deleteMonitor = () => {
    api.delete(`/monitors/${monitor.id}`).then(refresh);
  };

  return (
    <div
      style={{
        border: "1px solid #ccc",
        padding: "12px",
        marginBottom: "10px",
        background: monitor.is_up ? "#e6fffa" : "#ffe6e6",
      }}
    >
      <h4>{monitor.url}</h4>
      <p>Status: {monitor.is_up ? "UP ✅" : "DOWN ❌"}</p>
      <p>Uptime: {monitor.uptime_percentage}%</p>
      <p>Last Checked: {monitor.last_checked_at || "Never"}</p>
      <p>Expected Status: {monitor.expected_status}</p>
      <p>Interval: {monitor.interval_seconds} seconds</p>

      <button onClick={runCheck}>Run Check</button>
      <button onClick={deleteMonitor} style={{ marginLeft: "10px" }}>
        Delete
      </button>

      <div style={{ marginTop: "10px" }}>
        <Link to={`/monitor/${monitor.id}`}>View Details</Link>
      </div>
    </div>
  );
}

export default MonitorCard;
