function InterviewQuestions({ questions }) {

  if (!questions) return null;

  return (
    <div className="bg-white shadow-md rounded-xl p-6 mt-6">

      <h2 className="text-2xl font-bold mb-4">
        🤖 AI Interview Questions
      </h2>

      <pre className="whitespace-pre-wrap">
        {questions}
      </pre>

    </div>
  );
}

export default InterviewQuestions;