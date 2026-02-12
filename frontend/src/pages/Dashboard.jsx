import { useEffect, useState } from "react";
import api from "../api/client";
import MonitorCard from "../components/MonitorCard";

function Dashboard() {
  const [filter, setFilter] = useState("");
  const [monitors, setMonitors] = useState([]);
  const [form, setForm] = useState({
    url: "",
    expected_status: "200",
    interval_seconds: 60,
  });

  const fetchMonitors = () => {
    api.get("/monitors").then((res) => setMonitors(res.data));
  };

  useEffect(() => {
    fetchMonitors();

    const interval = setInterval(fetchMonitors, 10000); // auto refresh every 10s
    return () => clearInterval(interval);
  }, []);

  const handleSubmit = (e) => {
    e.preventDefault();

    api.post("/monitors/", form).then(() => {
      setForm({ url: "", expected_status: 200, interval_seconds: 60 });
      fetchMonitors();
    })
    .catch((err) => {
      alert(
        err.response?.data?.detail ||
          "Failed to create monitor. Please check the URL and try again."
      );
    });
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>UptimeWatch Dashboard</h2>

      <input
        type="text"
        placeholder="Filter by URL..."
        value={filter}
        onChange={(e) => setFilter(e.target.value)}
        style={{ marginBottom: "15px", display: "block" }}
        />


      {/* Create Monitor Form */}
      <form onSubmit={handleSubmit} style={{ marginBottom: "20px" }}>
        <input
          type="text"
          placeholder="Enter URL"
          value={form.url}
          onChange={(e) => setForm({ ...form, url: e.target.value })}
          required
        />
        <input
          type="text"
          placeholder="Expected Status (e.g. 200, 2xx, 2xx,3xx)"
          value={form.expected_status}
          onChange={(e) =>
            setForm({ ...form, expected_status: e.target.value })
          }
        />
        <input
          type="number"
          placeholder="Interval (seconds)"
          value={form.interval_seconds}
          onChange={(e) =>
            setForm({ ...form, interval_seconds: parseInt(e.target.value) })
          }
        />
        <button type="submit">Add Monitor</button>
      </form>

      {monitors
        .filter((monitor) =>
            monitor.url.toLowerCase().includes(filter.toLowerCase())
        )
        .map((monitor) => (
        <MonitorCard
          key={monitor.id}
          monitor={monitor}
          refresh={fetchMonitors}
        />
      ))}
    </div>
  );
}

export default Dashboard;
