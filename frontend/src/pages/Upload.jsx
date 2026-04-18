import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useDropzone } from "react-dropzone";
import { uploadDataset } from "../api";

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
    <div>
      <h1 style={{ marginBottom: "1.5rem", color: "#c4b5fd" }}>
        Upload Your Dataset
      </h1>
      <div
        {...getRootProps()}
        className={`dropzone ${isDragActive ? "active" : ""}`}
      >
        <input {...getInputProps()} />
        <div className="icon">+</div>
        {uploading ? (
          <p>Uploading...</p>
        ) : isDragActive ? (
          <p>Drop your CSV file here</p>
        ) : (
          <p>Drag & drop a CSV file here, or click to browse</p>
        )}
      </div>
      {error && <div className="error" style={{ marginTop: "1rem" }}>{error}</div>}
    </div>
  );
}

export default Upload;
