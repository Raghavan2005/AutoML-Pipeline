import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000/api",
});

export const uploadDataset = (file) => {
  const formData = new FormData();
  formData.append("file", file);
  return api.post("/datasets/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
};

export const getDataset = (id) => api.get(`/datasets/${id}`);
export const getEDA = (id) => api.get(`/datasets/${id}/eda`);
export const createExperiment = (data) => api.post("/experiments/", data);
export const getExperiment = (id) => api.get(`/experiments/${id}`);
export const getLeaderboard = (id) => api.get(`/experiments/${id}/leaderboard`);
export const getLogs = (id, after = 0) =>
  api.get(`/experiments/${id}/logs`, { params: { after } });
export const downloadModel = (id) =>
  api.get(`/models/${id}/download`, { responseType: "blob" });
export const getImportance = (id) => api.get(`/models/${id}/importance`);

export default api;
