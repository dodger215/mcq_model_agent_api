import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { UploadCloud, FileText, BookOpenCheck } from "lucide-react";
import jsPDF from "jspdf";

const FileUploadForm = () => {
  const [file, setFile] = useState<File | null>(null);
  const [numQuestions, setNumQuestions] = useState<number>(5);
  const [questions, setQuestions] = useState<any[] | null>(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file || numQuestions < 1) {
      setMessage("Please select a valid file and number of questions.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);
    formData.append("number", numQuestions.toString());

    setLoading(true);
    try {
      const res = await fetch("http://localhost:8000/generate/question/", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      if (data.question) {
        setQuestions(data.question);
        setMessage("Questions generated successfully!");
      } else {
        setMessage("Invalid response received.");
      }
    } catch (error) {
      setMessage("Error submitting the form.");
    } finally {
      setLoading(false);
    }
  };

  const handleExportPDF = () => {
    const doc = new jsPDF();
    let y = 20;

    doc.setFontSize(16);
    doc.text("Generated Questions", 14, y);
    y += 10;

    questions?.forEach((q, index) => {
        if (y > 270) { // Add new page if close to bottom
        doc.addPage();
        y = 20;
        }

        doc.setFontSize(12);
        doc.text(`Q${index + 1}. ${q.question}`, 14, y);
        y += 7;

        doc.setFontSize(11);
        doc.text(`A) ${q.options.A}`, 20, y);
        y += 6;
        doc.text(`B) ${q.options.B}`, 20, y);
        y += 6;
        doc.text(`C) ${q.options.C}`, 20, y);
        y += 6;
        doc.text(`D) ${q.options.D}`, 20, y);
        y += 6
        doc.text(`Ans: ${q.answer}`, 20, y);
        y += 6;
        doc.text(`Explanation: ${q.explanation}`, 20, y);
        y += 10;
    });

    doc.save("questions.pdf");
    };
  const handleStartTest = () => {
    localStorage.setItem("questions", JSON.stringify(questions));
    navigate("/test");
  };

  return (
    <div className="container py-5">
      <div className="row justify-content-center">
        <div className="col-md-8 col-lg-6">
          <form onSubmit={handleSubmit} className="card shadow p-4">
            <h2 className="text-center mb-4">Upload File for Question Generation</h2>

            {/* File Upload */}
            <div className="mb-3">
              <label htmlFor="file-upload" className="form-label fw-bold">
                <UploadCloud className="me-2" />
                {file ? file.name : "Choose a file (.pdf, .ppt, .docx)"}
              </label>
              <input
                id="file-upload"
                type="file"
                accept=".pdf,.docx,.ppt,.pptx"
                onChange={(e) => setFile(e.target.files?.[0] || null)}
                className="form-control"
              />
            </div>

            {/* Number of Questions */}
            <div className="mb-3">
              <label htmlFor="num-questions" className="form-label">Number of Questions</label>
              <input
                type="number"
                min={1}
                id="num-questions"
                className="form-control"
                value={numQuestions}
                onChange={(e) => setNumQuestions(Number(e.target.value))}
              />
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={loading}
              className="btn btn-primary w-100"
            >
              {loading ? "Uploading..." : "Generate Questions"}
            </button>

            {/* Message */}
            {message && (
              <div className="alert alert-info text-center mt-3">{message}</div>
            )}

            {/* After Questions Are Ready */}
            {questions && (
              <div className="mt-4 d-grid gap-2">
                <button
                  type="button"
                  onClick={handleExportPDF}
                  className="btn btn-secondary d-flex align-items-center justify-content-center gap-2"
                >
                  <FileText size={18} /> Export Questions to PDF
                </button>

                <button
                  type="button"
                  onClick={handleStartTest}
                  className="btn btn-success d-flex align-items-center justify-content-center gap-2"
                >
                  <BookOpenCheck size={18} /> Test Myself
                </button>
              </div>
            )}
          </form>
        </div>
      </div>
    </div>
  );
};

export default FileUploadForm;
