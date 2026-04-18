import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { getEDA, createExperiment, getExperiment } from "../api";

function Experiment() {
  const { datasetId } = useParams();
  const navigate = useNavigate();
  const [columns, setColumns] = useState([]);
  const [targetCol, setTargetCol] = useState("");
  const [taskType, setTaskType] = useState("classification");
  const [experimentId, setExperimentId] = useState(null);
  const [status, setStatus] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    getEDA(datasetId).then((res) => {
      setColumns(res.data.column_names);
      if (res.data.column_names.length > 0) {
        setTargetCol(res.data.column_names[res.data.column_names.length - 1]);
      }
    });
  }, [datasetId]);

  const startTraining = async () => {
    setError(null);
    try {
      const res = await createExperiment({
        dataset_id: parseInt(datasetId),
        target_column: targetCol,
        task_type: taskType,
      });
      setExperimentId(res.data.id);
      setStatus(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Failed to start experiment");
    }
  };

  useEffect(() => {
    if (!experimentId) return;
    const interval = setInterval(async () => {
      const res = await getExperiment(experimentId);
      setStatus(res.data);
      if (res.data.status === "completed" || res.data.status === "failed") {
        clearInterval(interval);
      }
    }, 2000);
    return () => clearInterval(interval);
  }, [experimentId]);

  const progress = status
    ? Math.round((status.completed_models / status.total_models) * 100)
    : 0;

  return (
    <div>
      <h1 style={{ marginBottom: "1.5rem", color: "#c4b5fd" }}>
        Configure Experiment
      </h1>

      {!experimentId && (
        <div className="card">
          <div className="form-group">
            <label>Target Column</label>
            <div className="select-wrapper">
              <select
                value={targetCol}
                onChange={(e) => setTargetCol(e.target.value)}
              >
                {columns.map((col) => (
                  <option key={col} value={col}>
                    {col}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div className="form-group">
            <label>Task Type</label>
            <div className="select-wrapper">
              <select
                value={taskType}
                onChange={(e) => setTaskType(e.target.value)}
              >
                <option value="classification">Classification</option>
                <option value="regression">Regression</option>
              </select>
            </div>
          </div>

          <button className="btn btn-primary" onClick={startTraining}>
            Start Auto-Training
          </button>

          {error && (
            <div className="error" style={{ marginTop: "1rem" }}>
              {error}
            </div>
          )}
        </div>
      )}

      {status && (
        <div className="card">
          <h2>Training Progress</h2>
          <div className="progress-container">
            <div className="progress-bar">
              <div
                className="progress-fill"
                style={{ width: `${progress}%` }}
              />
            </div>
            <div className="progress-text">
              {status.completed_models} / {status.total_models} models trained (
              {progress}%)
            </div>
          </div>

          {status.status === "completed" && (
            <div style={{ textAlign: "center", marginTop: "1.5rem" }}>
              <p style={{ color: "#10b981", marginBottom: "1rem" }}>
                All models trained successfully!
              </p>
              <button
                className="btn btn-success"
                onClick={() => navigate(`/leaderboard/${experimentId}`)}
              >
                View Leaderboard
              </button>
            </div>
          )}

          {status.status === "failed" && (
            <div className="error" style={{ marginTop: "1rem" }}>
              Experiment failed. Please check your data and try again.
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default Experiment;
