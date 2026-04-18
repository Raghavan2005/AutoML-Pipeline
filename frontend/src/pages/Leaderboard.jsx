import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
  RadarChart,
  Radar,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
} from "recharts";
import { getLeaderboard, getExperiment, downloadModel } from "../api";

function Leaderboard() {
  const { experimentId } = useParams();
  const [models, setModels] = useState([]);
  const [experiment, setExperiment] = useState(null);
  const [selectedModel, setSelectedModel] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([getLeaderboard(experimentId), getExperiment(experimentId)])
      .then(([lb, exp]) => {
        setModels(lb.data);
        setExperiment(exp.data);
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

  if (loading) return <div className="loading">Loading leaderboard...</div>;

  const metricKeys = models[0]?.metrics
    ? Object.keys(models[0].metrics).filter((k) => k !== "error")
    : [];

  const comparisonData = metricKeys.map((key) => {
    const entry = { metric: key };
    models.forEach((m) => {
      if (m.metrics && m.metrics[key] != null) {
        entry[m.algorithm_name] = m.metrics[key];
      }
    });
    return entry;
  });

  const radarData = metricKeys.map((key) => {
    const entry = { metric: key };
    models.slice(0, 3).forEach((m) => {
      if (m.metrics && m.metrics[key] != null) {
        entry[m.algorithm_name] = m.metrics[key];
      }
    });
    return entry;
  });

  const colors = ["#6366f1", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6", "#06b6d4"];

  const getRankClass = (rank) => {
    if (rank === 1) return "rank-1";
    if (rank === 2) return "rank-2";
    if (rank === 3) return "rank-3";
    return "rank-other";
  };

  return (
    <div>
      <h1 style={{ marginBottom: "1.5rem", color: "#c4b5fd" }}>
        Model Leaderboard
      </h1>

      <div className="card">
        <div style={{ overflowX: "auto" }}>
          <table>
            <thead>
              <tr>
                <th>Rank</th>
                <th>Model</th>
                {metricKeys.map((k) => (
                  <th key={k}>{k.toUpperCase()}</th>
                ))}
                <th>Time (s)</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {models.map((m) => (
                <tr
                  key={m.id}
                  style={{
                    cursor: "pointer",
                    background:
                      selectedModel?.id === m.id
                        ? "rgba(99, 102, 241, 0.1)"
                        : undefined,
                  }}
                  onClick={() => setSelectedModel(m)}
                >
                  <td>
                    {m.rank && (
                      <span className={`rank-badge ${getRankClass(m.rank)}`}>
                        {m.rank}
                      </span>
                    )}
                  </td>
                  <td style={{ fontWeight: 600 }}>{m.algorithm_name}</td>
                  {metricKeys.map((k) => (
                    <td key={k}>
                      {m.metrics && m.metrics[k] != null
                        ? m.metrics[k].toFixed(4)
                        : "-"}
                    </td>
                  ))}
                  <td>{m.training_time}</td>
                  <td>
                    <button
                      className="btn btn-primary"
                      style={{ padding: "0.3rem 0.8rem", fontSize: "0.8rem" }}
                      onClick={(e) => {
                        e.stopPropagation();
                        handleDownload(m.id, m.algorithm_name);
                      }}
                    >
                      Download
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(400px, 1fr))",
          gap: "1.5rem",
        }}
      >
        <div className="card">
          <h2>Metric Comparison</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={comparisonData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#2d2d6b" />
              <XAxis dataKey="metric" tick={{ fill: "#94a3b8", fontSize: 12 }} />
              <YAxis tick={{ fill: "#94a3b8", fontSize: 12 }} />
              <Tooltip
                contentStyle={{
                  background: "#1a1a3e",
                  border: "1px solid #2d2d6b",
                }}
              />
              {models.map((m, i) => (
                <Bar
                  key={m.algorithm_name}
                  dataKey={m.algorithm_name}
                  fill={colors[i % colors.length]}
                  radius={[2, 2, 0, 0]}
                />
              ))}
            </BarChart>
          </ResponsiveContainer>
        </div>

        {radarData.length > 2 && (
          <div className="card">
            <h2>Top 3 Radar</h2>
            <ResponsiveContainer width="100%" height={300}>
              <RadarChart data={radarData}>
                <PolarGrid stroke="#2d2d6b" />
                <PolarAngleAxis
                  dataKey="metric"
                  tick={{ fill: "#94a3b8", fontSize: 11 }}
                />
                <PolarRadiusAxis tick={{ fill: "#94a3b8", fontSize: 10 }} />
                {models.slice(0, 3).map((m, i) => (
                  <Radar
                    key={m.algorithm_name}
                    name={m.algorithm_name}
                    dataKey={m.algorithm_name}
                    stroke={colors[i]}
                    fill={colors[i]}
                    fillOpacity={0.15}
                  />
                ))}
                <Tooltip
                  contentStyle={{
                    background: "#1a1a3e",
                    border: "1px solid #2d2d6b",
                  }}
                />
              </RadarChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>

      {selectedModel?.feature_importance &&
        Object.keys(selectedModel.feature_importance).length > 0 && (
          <div className="card">
            <h2>Feature Importance - {selectedModel.algorithm_name}</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart
                data={Object.entries(selectedModel.feature_importance)
                  .map(([name, value]) => ({ name, value }))
                  .sort((a, b) => b.value - a.value)}
                layout="vertical"
              >
                <CartesianGrid strokeDasharray="3 3" stroke="#2d2d6b" />
                <XAxis
                  type="number"
                  tick={{ fill: "#94a3b8", fontSize: 12 }}
                />
                <YAxis
                  type="category"
                  dataKey="name"
                  width={150}
                  tick={{ fill: "#94a3b8", fontSize: 11 }}
                />
                <Tooltip
                  contentStyle={{
                    background: "#1a1a3e",
                    border: "1px solid #2d2d6b",
                  }}
                />
                <Bar dataKey="value" fill="#818cf8" radius={[0, 4, 4, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}
    </div>
  );
}

export default Leaderboard;
