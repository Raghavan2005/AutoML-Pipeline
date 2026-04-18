import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import Upload from "./pages/Upload";
import EDA from "./pages/EDA";
import Experiment from "./pages/Experiment";
import Leaderboard from "./pages/Leaderboard";
import "./App.css";

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <Link to="/" className="logo">
            AutoML Pipeline
          </Link>
          <div className="nav-links">
            <Link to="/">Upload</Link>
          </div>
        </nav>
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Upload />} />
            <Route path="/eda/:datasetId" element={<EDA />} />
            <Route path="/experiment/:datasetId" element={<Experiment />} />
            <Route
              path="/leaderboard/:experimentId"
              element={<Leaderboard />}
            />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
