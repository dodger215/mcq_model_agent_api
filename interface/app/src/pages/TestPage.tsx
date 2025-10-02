import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

interface Question {
  question: string;
  options: { A: string; B: string; C: string; D: string };
  answer: string;
  explanation: string;
}

const TestPage = () => {
  const [questions, setQuestions] = useState<Question[]>([]);
  const [answers, setAnswers] = useState<Record<number, string>>({});
  const [submitted, setSubmitted] = useState(false);
  const [score, setScore] = useState(0);
  const navigate = useNavigate();

  useEffect(() => {
    const stored = localStorage.getItem("questions");
    if (stored) {
      setQuestions(JSON.parse(stored));
    } else {
      navigate("/");
    }
  }, [navigate]);

  const handleOptionChange = (index: number, option: string) => {
    setAnswers((prev) => ({ ...prev, [index]: option }));
  };

  const handleSubmit = () => {
    let correct = 0;
    questions.forEach((q, i) => {
      if (answers[i] === q.answer) correct++;
    });
    setScore(correct);
    setSubmitted(true);
  };

  const handleClose = () => {
    localStorage.clear();
    navigate("/");
  };

  return (
    <div
      className="min-vh-100 py-5"
      style={{ backgroundColor: "var(--color-bg)", color: "var(--color-text)" }}
    >

      <div className="container">
        <button className="btn-close" onClick={() => handleClose()}></button>
        <h1 className="text-center mb-5 fw-bold">Self Test</h1>

        {questions.map((q, i) => (
          <div
            key={i}
            className="mb-4 p-4 border rounded"
            style={{
              backgroundColor: "var(--color-surface)",
              borderColor: "var(--color-border)",
            }}
          >
            <h5 className="fw-semibold mb-3">
              Q{i + 1}. {q.question}
            </h5>
            <div className="d-grid gap-2">
              {Object.entries(q.options).map(([key, value]) => {
                let bg = "";
                if (submitted) {
                  if (key === q.answer) bg = "bg-success bg-opacity-25 border-success";
                  else if (answers[i] === key) bg = "bg-danger bg-opacity-25 border-danger";
                } else if (answers[i] === key) {
                  bg = "border-info bg-opacity-10";
                }

                return (
                  <label
                    key={key}
                    className={`form-control d-flex align-items-center gap-2 border ${bg}`}
                    style={{ cursor: "pointer" }}
                  >
                    <input
                      type="radio"
                      name={`q-${i}`}
                      value={key}
                      disabled={submitted}
                      checked={answers[i] === key}
                      onChange={() => handleOptionChange(i, key)}
                      className="form-check-input me-2"
                    />
                    {key}) {value}
                  </label>
                );
              })}
            </div>

            {submitted && (
              <div className="mt-3">
                <strong>Explanation:</strong> {q.explanation}
              </div>
            )}
          </div>
        ))}

        {!submitted ? (
          <button
            onClick={handleSubmit}
            className="btn w-100"
            style={{
              backgroundColor: "var(--color-primary)",
              color: "var(--color-text)",
            }}
          >
            Submit Answers
          </button>
        ) : (
          <div className="text-center mt-5">
            <h4 className="fw-bold mb-3">
              You scored {score} / {questions.length}
            </h4>
            <button
              className="btn"
              style={{
                backgroundColor: "var(--color-accent)",
                color: "var(--color-text)",
              }}
              onClick={handleClose}
            >
              Go Back to Upload
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default TestPage;
