import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
} from "recharts";
import { getEDA } from "../api";
import Stepper from "../components/Stepper";

function SkeletonLoader() {
  return (
    <div>
      <div className="stats-grid">
        {[1, 2, 3, 4].map((i) => (
          <div key={i} className="skeleton skeleton-card" />
        ))}
      </div>
      <div className="card">
        <div className="skeleton skeleton-line" style={{ width: "30%" }} />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" />
        <div className="skeleton skeleton-line" />
      </div>
    </div>
  );
}

function EDA() {
  const { datasetId } = useParams();
  const navigate = useNavigate();
  const [eda, setEda] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getEDA(datasetId)
      .then((res) => setEda(res.data))
      .finally(() => setLoading(false));
  }, [datasetId]);

  if (loading) return <><Stepper current={2} /><SkeletonLoader /></>;
  if (!eda) return <div className="error">Failed to load</div>;

  const numericCols = eda.columns.filter((c) => c.type === "numerical");
  const catCols = eda.columns.filter((c) => c.type === "categorical");

  return (
    <div className="fade-in">
      <Stepper current={2} />
      <h1 className="page-title">Data Exploration</h1>

      <div className="stats-grid">
        <div className="stat-card"><div className="value">{eda.num_rows}</div><div className="label">Rows</div></div>
        <div className="stat-card"><div className="value">{eda.num_cols}</div><div className="label">Columns</div></div>
        <div className="stat-card"><div className="value">{numericCols.length}</div><div className="label">Numeric</div></div>
        <div className="stat-card"><div className="value">{catCols.length}</div><div className="label">Categorical</div></div>
      </div>

      <div className="card">
        <h2>Columns</h2>
        <table>
          <thead>
            <tr><th>Name</th><th>Type</th><th>Missing</th><th>Unique</th><th>Mean / Top</th></tr>
          </thead>
          <tbody>
            {eda.columns.map((col) => (
              <tr key={col.name}>
                <td style={{ fontWeight: 600 }}>{col.name}</td>
                <td>{col.type}</td>
                <td>{col.missing} ({col.missing_pct}%)</td>
                <td>{col.unique}</td>
                <td>{col.type === "numerical" ? col.mean : col.top_values ? Object.keys(col.top_values)[0] : "-"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {Object.keys(eda.distributions).length > 0 && (
        <div className="card">
          <h2>Distributions</h2>
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "1rem" }}>
            {Object.entries(eda.distributions).slice(0, 4).map(([col, dist]) => (
              <div key={col}>
                <div style={{ fontSize: "0.75rem", color: "#999", marginBottom: "0.3rem", fontWeight: 600 }}>{col}</div>
                <ResponsiveContainer width="100%" height={120}>
                  <BarChart data={dist.counts.map((count, i) => ({ bin: dist.bin_edges[i].toFixed(1), count }))}>
                    <XAxis dataKey="bin" tick={{ fontSize: 9, fill: "#999" }} interval="preserveStartEnd" />
                    <YAxis tick={{ fontSize: 9, fill: "#999" }} />
                    <Tooltip contentStyle={{ fontSize: "0.75rem", border: "1px solid #eee", borderRadius: "6px" }} />
                    <Bar dataKey="count" fill="#000" radius={[3, 3, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="card">
        <h2>Preview</h2>
        <div style={{ overflowX: "auto" }}>
          <table>
            <thead><tr>{eda.column_names.map((c) => <th key={c}>{c}</th>)}</tr></thead>
            <tbody>
              {eda.preview.slice(0, 5).map((row, i) => (
                <tr key={i}>{eda.column_names.map((c) => <td key={c}>{String(row[c] ?? "")}</td>)}</tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <button className="btn btn-primary" onClick={() => navigate(`/experiment/${datasetId}`)}>
        Train Models
      </button>
    </div>
  );
}

export default EDA;
