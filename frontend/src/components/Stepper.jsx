const STEPS = ["Upload", "Explore", "Configure", "Training", "Results"];

function Stepper({ current }) {
  return (
    <div className="stepper">
      {STEPS.map((label, i) => {
        const step = i + 1;
        const isDone = step < current;
        const isActive = step === current;

        return (
          <div key={label} className="stepper-item">
            {i > 0 && (
              <div className={`stepper-line ${isDone ? "done" : ""}`} />
            )}
            <div
              className={`stepper-circle ${isDone ? "done" : ""} ${isActive ? "active" : ""}`}
            >
              {isDone ? (
                <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                  <path d="M2 6L5 9L10 3" stroke="#fff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
              ) : (
                step
              )}
            </div>
            <span
              className={`stepper-label ${isDone ? "done" : ""} ${isActive ? "active" : ""}`}
            >
              {label}
            </span>
          </div>
        );
      })}
    </div>
  );
}

export default Stepper;
