import { useState, useEffect, useRef } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { getEDA, createExperiment, getExperiment, getLogs } from "../api";
import Stepper from "../components/Stepper";

function Experiment() {
  const { datasetId } = useParams();
  const navigate = useNavigate();
  const [columns, setColumns] = useState([]);
  const [targetCol, setTargetCol] = useState("");
  const [taskType, setTaskType] = useState("classification");
  const [experimentId, setExperimentId] = useState(null);
  const [status, setStatus] = useState(null);
  const [logs, setLogs] = useState([]);
  const [error, setError] = useState(null);
  const [starting, setStarting] = useState(false);
  const logRef = useRef(null);
  const lastLogId = useRef(0);

  const isTraining = status && status.status === "running";
  const isDone = status && status.status === "completed";
  const step = !experimentId ? 3 : isDone ? 4 : 4;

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
    setLogs([]);
    setStarting(true);
    lastLogId.current = 0;
    try {
      const res = await createExperiment({
        dataset_id: parseInt(datasetId),
        target_column: targetCol,
        task_type: taskType,
      });
      setExperimentId(res.data.id);
      setStatus(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Failed to start");
    } finally {
      setStarting(false);
    }
  };

  useEffect(() => {
    if (!experimentId) return;
    const interval = setInterval(async () => {
      const [statusRes, logsRes] = await Promise.all([
        getExperiment(experimentId),
        getLogs(experimentId, lastLogId.current),
      ]);
      setStatus(statusRes.data);
      if (logsRes.data.length > 0) {
        setLogs((prev) => [...prev, ...logsRes.data]);
        lastLogId.current = logsRes.data[logsRes.data.length - 1].id;
      }
      if (statusRes.data.status === "completed" || statusRes.data.status === "failed") {
        clearInterval(interval);
      }
    }, 1000);
    return () => clearInterval(interval);
  }, [experimentId]);

  useEffect(() => {
    if (logRef.current) {
      logRef.current.scrollTop = logRef.current.scrollHeight;
    }
  }, [logs]);

  const progress = status
    ? Math.round((status.completed_models / status.total_models) * 100)
    : 0;

  const getLevelColor = (level) => {
    if (level === "ERROR") return "#ff6b6b";
    if (level === "SUCCESS") return "#51cf66";
    return "#888";
  };

  const formatTime = (ts) => new Date(ts).toLocaleTimeString("en-US", { hour12: false });

  return (
    <div className="fade-in">
      <Stepper current={step} />

      {!experimentId && (
        <>
          <h1 className="page-title">Configure</h1>
          <div className="card">
            <div className="form-group">
              <label>Target Column</label>
              <select value={targetCol} onChange={(e) => setTargetCol(e.target.value)}>
                {columns.map((col) => <option key={col} value={col}>{col}</option>)}
              </select>
            </div>
            <div className="form-group">
              <label>Task Type</label>
              <select value={taskType} onChange={(e) => setTaskType(e.target.value)}>
                <option value="classification">Classification</option>
                <option value="regression">Regression</option>
              </select>
            </div>
            <button className="btn btn-primary" onClick={startTraining} disabled={starting}>
              {starting ? <><span className="spinner" style={{ width: 14, height: 14, borderWidth: 2, marginRight: 6, verticalAlign: "middle" }} /> Starting...</> : "Start Training"}
            </button>
            {error && <div className="error">{error}</div>}
          </div>
        </>
      )}

      {status && (
        <>
          <h1 className="page-title">Training</h1>
          <div className="card fade-in">
            <h2>Progress</h2>
            <div className="progress-bar">
              <div className="progress-fill" style={{ width: `${progress}%` }} />
            </div>
            <div className="progress-text">
              {status.completed_models} / {status.total_models} models &middot; {progress}%
            </div>

            {isDone && (
              <div style={{ textAlign: "center", marginTop: "1.2rem" }} className="fade-in">
                <button className="btn btn-primary" onClick={() => navigate(`/leaderboard/${experimentId}`)}>
                  View Results
                </button>
              </div>
            )}

            {status.status === "failed" && (
              <div className="error">Experiment failed. Check your data and try again.</div>
            )}
          </div>

          <div className="card fade-in">
            <h2>Logs</h2>
            <div className="log-box" ref={logRef}>
              {logs.length === 0 && (
                <div style={{ color: "#444" }}>Waiting for logs...</div>
              )}
              {logs.map((log) => (
                <div key={log.id} style={{ display: "flex", gap: "0.5rem" }}>
                  <span style={{ color: "#555", flexShrink: 0 }}>{formatTime(log.timestamp)}</span>
                  <span style={{ color: getLevelColor(log.level), flexShrink: 0, minWidth: 55 }}>[{log.level}]</span>
                  <span style={{ color: getLevelColor(log.level) }}>{log.message}</span>
                </div>
              ))}
              {isTraining && (
                <span style={{ color: "#fff", animation: "blink 1s infinite" }}>_</span>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
}

export default Experiment;
