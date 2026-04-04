import React, { useState } from "react";

function App() {
  const [jobDescription, setJobDescription] = useState("");
  const [files, setFiles] = useState([]);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleFileChange = (e) => {
    setFiles(e.target.files);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setFiles(e.dataTransfer.files);
  };

  const handleSubmit = async () => {
    if (!jobDescription || files.length === 0) {
      setError("Please add job description and upload files");
      return;
    }

    setLoading(true);
    setError("");
    setResults([]);

    const formData = new FormData();
    formData.append("job_description", jobDescription);

    for (let i = 0; i < files.length; i++) {
      formData.append("files", files[i]);
    }

    try {
      const response = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      setResults(data.results || []);
    } catch (err) {
      setError("Failed to connect to backend");
    }

    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white p-6">

      {/* Header */}
      <div className="max-w-4xl mx-auto mb-6">
        <h1 className="text-3xl font-bold">AI Resume Analyzer</h1>
        <p className="text-gray-400">
          Upload resumes and match them against a job description
        </p>
      </div>

      {/* Main Card */}
      <div className="max-w-4xl mx-auto bg-gray-800 rounded-xl shadow p-6">

        {/* Job Description */}
        <textarea
          className="w-full p-3 border border-gray-600 bg-gray-700 rounded-lg mb-4 focus:outline-none focus:ring-2 focus:ring-blue-400"
          rows="4"
          placeholder="Paste Job Description..."
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
        />

        {/* Drag & Drop */}
        <div
          onDragOver={(e) => e.preventDefault()}
          onDrop={handleDrop}
          className="border-2 border-dashed border-gray-500 p-6 text-center rounded-lg mb-4 hover:border-blue-400"
        >
          <p className="text-gray-400 mb-2">
            Drag & drop resumes here
          </p>

          <input
            type="file"
            multiple
            onChange={handleFileChange}
            className="hidden"
            id="fileUpload"
          />

          <label
            htmlFor="fileUpload"
            className="text-blue-400 cursor-pointer"
          >
            Browse Files
          </label>

          {files.length > 0 && (
            <p className="text-sm text-gray-400 mt-2">
              {files.length} file(s) selected
            </p>
          )}
        </div>

        {/* Button */}
        <button
          onClick={handleSubmit}
          disabled={loading}
          className="w-full bg-blue-500 py-2 rounded-lg hover:bg-blue-600 transition"
        >
          {loading ? "Analyzing..." : "Analyze Resumes"}
        </button>

        {/* Error */}
        {error && (
          <p className="text-red-400 mt-3 text-center">{error}</p>
        )}

      </div>

      {/* Results */}
      <div className="max-w-4xl mx-auto mt-6">
        <h2 className="text-xl font-semibold mb-3">Results</h2>

        {results.map((res, index) => {
          const badge =
            index === 0 ? "🥇 Top Match" :
            index === 1 ? "🥈 Second" :
            index === 2 ? "🥉 Third" : "";

          return (
            <div
              key={index}
              className={`p-4 mb-3 rounded-lg shadow flex justify-between items-center ${
                index === 0
                  ? "bg-green-900 border border-green-500"
                  : "bg-gray-800"
              }`}
            >
              <div>
                <h3 className="font-bold text-lg">{res.name}</h3>
                <p className="text-sm text-gray-400">
                  Skills: {res.skills.join(", ")}
                </p>
              </div>

              <div className="text-right">
                <p className="text-xl font-bold text-blue-400">
                  {(res.score * 100).toFixed(1)}%
                </p>

                {badge && (
                  <p className="text-sm">{badge}</p>
                )}
              </div>
            </div>
          );
        })}
      </div>

    </div>
  );
}

export default App;