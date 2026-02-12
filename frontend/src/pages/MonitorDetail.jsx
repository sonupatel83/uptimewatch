import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/client";
import ResponseChart from "../components/ResponseChart";

function MonitorDetail() {
  const { id } = useParams();
  const [checks, setChecks] = useState([]);
  const [trend, setTrend] = useState([]);
  const [limit, setLimit] = useState(10);


//   useEffect(() => {
//     api.get(`/checks/monitor/${id}?limit=10`).then((res) => setChecks(res.data));
//     api.get(`/checks/monitor/${id}/trend?limit=10`).then((res) => setTrend(res.data));
//   }, [id]);

useEffect(() => {
const fetchData = () => {
    api.get(`/checks/monitor/${id}?limit=${limit}`).then((res) => setChecks(res.data));
    api.get(`/checks/monitor/${id}/trend?limit=${limit}`).then((res) =>
    setTrend(res.data)
    );
};

fetchData();
const interval = setInterval(fetchData, 10000);

return () => clearInterval(interval);
}, [id, limit]);


  return (
    <div style={{ padding: "20px" }}>
      <h2>Monitor Details</h2>

      <input
        type="number"
        value={limit}
        onChange={(e) => setLimit(parseInt(e.target.value))}
        style={{ marginBottom: "10px" }}
        />


      <ResponseChart data={trend} />

      <h3>Recent Checks</h3>
      <table border="1" cellPadding="5">
        <thead>
          <tr>
            <th>Time</th>
            <th>Status</th>
            <th>Response Time (ms)</th>
          </tr>
        </thead>
        <tbody>
          {checks.map((c) => (
            <tr key={c.id}>
              <td>{c.checked_at}</td>
              <td>{c.is_success ? "Success" : "Fail"}</td>
              <td>{c.response_time_ms}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default MonitorDetail;
