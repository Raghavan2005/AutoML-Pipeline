import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts";
import { getEDA } from "../api";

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

  if (loading) return <div className="loading">Analyzing your data...</div>;
  if (!eda) return <div className="error">Failed to load EDA</div>;

  const numericCols = eda.columns.filter((c) => c.type === "numerical");
  const catCols = eda.columns.filter((c) => c.type === "categorical");

  return (
    <div>
      <h1 style={{ marginBottom: "1.5rem", color: "#c4b5fd" }}>
        Data Exploration
      </h1>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="value">{eda.num_rows}</div>
          <div className="label">Rows</div>
        </div>
        <div className="stat-card">
          <div className="value">{eda.num_cols}</div>
          <div className="label">Columns</div>
        </div>
        <div className="stat-card">
          <div className="value">{numericCols.length}</div>
          <div className="label">Numeric</div>
        </div>
        <div className="stat-card">
          <div className="value">{catCols.length}</div>
          <div className="label">Categorical</div>
        </div>
      </div>

      <div className="card">
        <h2>Column Details</h2>
        <div style={{ overflowX: "auto" }}>
          <table>
            <thead>
              <tr>
                <th>Column</th>
                <th>Type</th>
                <th>Missing</th>
                <th>Unique</th>
                <th>Mean / Top Value</th>
              </tr>
            </thead>
            <tbody>
              {eda.columns.map((col) => (
                <tr key={col.name}>
                  <td>{col.name}</td>
                  <td>{col.type}</td>
                  <td>
                    {col.missing} ({col.missing_pct}%)
                  </td>
                  <td>{col.unique}</td>
                  <td>
                    {col.type === "numerical"
                      ? col.mean
                      : col.top_values
                        ? Object.keys(col.top_values)[0]
                        : "-"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {Object.keys(eda.distributions).length > 0 && (
        <div className="card">
          <h2>Distributions</h2>
          <div
            style={{
              display: "grid",
              gridTemplateColumns: "repeat(auto-fit, minmax(350px, 1fr))",
              gap: "1.5rem",
            }}
          >
            {Object.entries(eda.distributions)
              .slice(0, 6)
              .map(([col, dist]) => {
                const chartData = dist.counts.map((count, i) => ({
                  bin: dist.bin_edges[i].toFixed(2),
                  count,
                }));
                return (
                  <div key={col}>
                    <h3
                      style={{
                        color: "#94a3b8",
                        fontSize: "0.9rem",
                        marginBottom: "0.5rem",
                      }}
                    >
                      {col}
                    </h3>
                    <ResponsiveContainer width="100%" height={200}>
                      <BarChart data={chartData}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#2d2d6b" />
                        <XAxis
                          dataKey="bin"
                          tick={{ fontSize: 10, fill: "#94a3b8" }}
                          interval="preserveStartEnd"
                        />
                        <YAxis tick={{ fontSize: 10, fill: "#94a3b8" }} />
                        <Tooltip
                          contentStyle={{
                            background: "#1a1a3e",
                            border: "1px solid #2d2d6b",
                          }}
                        />
                        <Bar dataKey="count" fill="#6366f1" radius={[2, 2, 0, 0]} />
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                );
              })}
          </div>
        </div>
      )}

      <div className="card">
        <h2>Data Preview</h2>
        <div style={{ overflowX: "auto" }}>
          <table>
            <thead>
              <tr>
                {eda.column_names.map((col) => (
                  <th key={col}>{col}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {eda.preview.slice(0, 10).map((row, i) => (
                <tr key={i}>
                  {eda.column_names.map((col) => (
                    <td key={col}>{String(row[col] ?? "")}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div style={{ textAlign: "center", marginTop: "2rem" }}>
        <button
          className="btn btn-primary"
          onClick={() => navigate(`/experiment/${datasetId}`)}
        >
          Start Training Models
        </button>
      </div>
    </div>
  );
}

export default EDA;
