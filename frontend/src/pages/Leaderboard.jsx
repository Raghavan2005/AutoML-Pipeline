import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
} from "recharts";
import { getLeaderboard, getExperiment, downloadModel } from "../api";
import Stepper from "../components/Stepper";

function SkeletonLoader() {
  return (
    <div>
      <div className="card">
        <div className="skeleton skeleton-line" style={{ width: "40%" }} />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" style={{ width: "70%" }} />
      </div>
    </div>
  );
}

function Leaderboard() {
  const { experimentId } = useParams();
  const [models, setModels] = useState([]);
  const [selectedModel, setSelectedModel] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([getLeaderboard(experimentId), getExperiment(experimentId)])
      .then(([lb]) => {
        setModels(lb.data);
        if (lb.data.length > 0) setSelectedModel(lb.data[0]);
      })
      .finally(() => setLoading(false));
  }, [experimentId]);

  const handleDownload = async (modelId, name) => {
    const res = await downloadModel(modelId);
    const url = window.URL.createObjectURL(new Blob([res.data]));
    const link = document.createElement("a");
    link.href = url;
    link.setAttribute("download", `${name.replace(/ /g, "_")}_model.joblib`);
    document.body.appendChild(link);
    link.click();
    link.remove();
  };

  if (loading) return <><Stepper current={5} /><SkeletonLoader /></>;

  const metricKeys = models[0]?.metrics
    ? Object.keys(models[0].metrics).filter((k) => k !== "error")
    : [];

  const comparisonData = metricKeys.map((key) => {
    const entry = { metric: key.toUpperCase() };
    models.forEach((m) => {
      if (m.metrics && m.metrics[key] != null) entry[m.algorithm_name] = m.metrics[key];
    });
    return entry;
  });

  const grays = ["#000", "#444", "#777", "#999", "#bbb", "#ddd"];

  const getRankClass = (rank) => {
    if (rank === 1) return "rank-1";
    if (rank === 2) return "rank-2";
    if (rank === 3) return "rank-3";
    return "rank-other";
  };

  return (
    <div className="fade-in">
      <Stepper current={5} />
      <h1 className="page-title">Results</h1>

      <div className="card">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Model</th>
              {metricKeys.map((k) => <th key={k}>{k.toUpperCase()}</th>)}
              <th>Time</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {models.map((m) => (
              <tr
                key={m.id}
                style={{
                  cursor: "pointer",
                  background: selectedModel?.id === m.id ? "#f5f5f5" : undefined,
                }}
                onClick={() => setSelectedModel(m)}
              >
                <td>
                  {m.rank && <span className={`rank-badge ${getRankClass(m.rank)}`}>{m.rank}</span>}
                </td>
                <td style={{ fontWeight: 600 }}>{m.algorithm_name}</td>
                {metricKeys.map((k) => (
                  <td key={k}>{m.metrics?.[k] != null ? m.metrics[k].toFixed(4) : "-"}</td>
                ))}
                <td style={{ color: "#999" }}>{m.training_time}s</td>
                <td>
                  <button
                    className="btn btn-primary btn-sm"
                    onClick={(e) => { e.stopPropagation(); handleDownload(m.id, m.algorithm_name); }}
                  >
                    Download
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>Comparison</h2>
        <ResponsiveContainer width="100%" height={260}>
          <BarChart data={comparisonData}>
            <XAxis dataKey="metric" tick={{ fontSize: 11, fill: "#999" }} />
            <YAxis tick={{ fontSize: 10, fill: "#999" }} />
            <Tooltip contentStyle={{ fontSize: "0.78rem", border: "1px solid #eee", borderRadius: "6px" }} />
            {models.map((m, i) => (
              <Bar key={m.algorithm_name} dataKey={m.algorithm_name} fill={grays[i % grays.length]} radius={[3, 3, 0, 0]} />
            ))}
          </BarChart>
        </ResponsiveContainer>
      </div>

      {selectedModel?.feature_importance && Object.keys(selectedModel.feature_importance).length > 0 && (
        <div className="card fade-in">
          <h2>Feature Importance &middot; {selectedModel.algorithm_name}</h2>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart
              data={Object.entries(selectedModel.feature_importance)
                .map(([name, value]) => ({ name, value }))
                .sort((a, b) => b.value - a.value)}
              layout="vertical"
            >
              <XAxis type="number" tick={{ fontSize: 10, fill: "#999" }} />
              <YAxis type="category" dataKey="name" width={130} tick={{ fontSize: 11, fill: "#666" }} />
              <Tooltip contentStyle={{ fontSize: "0.78rem", border: "1px solid #eee", borderRadius: "6px" }} />
              <Bar dataKey="value" fill="#000" radius={[0, 4, 4, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}

export default Leaderboard;
