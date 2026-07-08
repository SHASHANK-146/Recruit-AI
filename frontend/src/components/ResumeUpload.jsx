function ResumeUpload({
  resume,
  setResume,
  jobDescription,
  setJobDescription,
  analyzeResume,
}) {
  return (
    <div className="bg-white rounded-xl shadow-md p-6 mt-6">

      <h2 className="text-2xl font-semibold mb-4">
        Upload Resume
      </h2>

      <input
        type="file"
        className="border p-2 rounded w-full"
        onChange={(e) => setResume(e.target.files[0])}
      />

      <h2 className="text-2xl font-semibold mt-6 mb-4">
        Job Description
      </h2>

      <textarea
        rows="8"
        value={jobDescription}
        onChange={(e) => setJobDescription(e.target.value)}
        className="border rounded p-3 w-full"
        placeholder="Paste Job Description..."
      />

      <button
        onClick={analyzeResume}
        className="mt-6 bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg"
      >
        Analyze Resume
      </button>

    </div>
  );
}

export default ResumeUpload;