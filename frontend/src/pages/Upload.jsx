import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useDropzone } from "react-dropzone";
import { uploadDataset } from "../api";
import Stepper from "../components/Stepper";

function Upload() {
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const onDrop = async (acceptedFiles) => {
    const file = acceptedFiles[0];
    if (!file) return;
    setUploading(true);
    setError(null);
    try {
      const res = await uploadDataset(file);
      navigate(`/eda/${res.data.id}`);
    } catch (err) {
      setError(err.response?.data?.detail || "Upload failed");
    } finally {
      setUploading(false);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { "text/csv": [".csv"] },
    multiple: false,
  });

  return (
    <div className="fade-in">
      <Stepper current={1} />
      <h1 className="page-title">Upload Dataset</h1>
      <div {...getRootProps()} className="dropzone">
        <input {...getInputProps()} />
        {uploading ? (
          <div className="loading-overlay" style={{ padding: "1rem" }}>
            <div className="spinner" />
            <p>Uploading...</p>
          </div>
        ) : isDragActive ? (
          <p>Drop it here</p>
        ) : (
          <>
            <div className="drop-icon">+</div>
            <p>Drag & drop a CSV file, or click to browse</p>
          </>
        )}
      </div>
      {error && <div className="error">{error}</div>}
    </div>
  );
}

export default Upload;
