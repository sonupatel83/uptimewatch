import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
} from "chart.js";
import { Line } from "react-chartjs-2";

ChartJS.register(LineElement, CategoryScale, LinearScale, PointElement);

function ResponseChart({ data }) {
  const chartData = {
    labels: data.map((d) => d.checked_at),
    datasets: [
      {
        label: "Response Time (ms)",
        data: data.map((d) => d.response_time_ms),
        borderWidth: 2,
      },
    ],
  };

  return <Line data={chartData} />;
}

export default ResponseChart;
