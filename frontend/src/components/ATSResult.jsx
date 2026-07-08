function ATSResult({ result }) {

  if (!result) return null;

  return (
    <div className="bg-white shadow-md rounded-xl p-6 mt-6">

      <h2 className="text-2xl font-bold">
        ATS Score
      </h2>

      <h1 className="text-5xl text-green-600 mt-4">
        {result.ats_score}%
      </h1>

      <h3 className="text-xl mt-6 font-semibold">
        Matched Skills
      </h3>

      <div className="flex flex-wrap gap-2 mt-2">
        {result.matched_skills.map(skill => (
          <span
            key={skill}
            className="bg-green-100 text-green-700 px-3 py-1 rounded-full"
          >
            {skill}
          </span>
        ))}
      </div>

      <h3 className="text-xl mt-6 font-semibold">
        Missing Skills
      </h3>

      <div className="flex flex-wrap gap-2 mt-2">
        {result.missing_skills.map(skill => (
          <span
            key={skill}
            className="bg-red-100 text-red-700 px-3 py-1 rounded-full"
          >
            {skill}
          </span>
        ))}
      </div>

      <h3 className="text-xl mt-6 font-semibold">
        Recommendation
      </h3>

      <p className="text-lg mt-2">
        {result.recommendation}
      </p>

    </div>
  );
}

export default ATSResult;