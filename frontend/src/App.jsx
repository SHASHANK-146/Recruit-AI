import { useState } from "react";
import api from "./services/api";

import Header from "./components/Header";
import ResumeUpload from "./components/ResumeUpload";
import ATSResult from "./components/ATSResult";
import InterviewQuestions from "./components/InterviewQuestions";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [questions, setQuestions] = useState("");

  const analyzeResume = async () => {
    if (!resume) {
      alert("Please upload a resume.");
      return;
    }

    if (!jobDescription) {
      alert("Please enter a Job Description.");
      return;
    }

    try {
      // Upload Resume
      const formData = new FormData();
      formData.append("file", resume);

      const uploadResponse = await api.post(
        "/resume/upload",
        formData
      );

      const resumeData = uploadResponse.data.resume;

      // ATS uses skills
      const resumeText = resumeData.skills.join(", ");

      // Prompt for Ollama
      const prompt = `
You are a Senior Technical Interviewer.

Candidate Name:
${resumeData.name}

Skills:
${resumeData.skills.join(", ")}

Experience:
${resumeData.experience}

Job Description:
${jobDescription}

Generate exactly 5 interview questions.

For each question provide:
1. Question
2. Difficulty
3. Expected Answer Points
`;

      // ATS Score
      const atsResponse = await api.post("/ats/score", {
        resume_text: resumeText,
        job_description: jobDescription,
      });

      setResult(atsResponse.data);

      // AI Questions
      const questionResponse = await api.post(
        "/interview/questions",
        {
          prompt: prompt,
        }
      );

      setQuestions(questionResponse.data.questions);

    } catch (error) {
      console.error(error);

      if (error.response) {
        console.log(error.response.data);
      }

      alert("Something went wrong.");
    }
  };

  return (
    <div className="min-h-screen bg-gray-100">

      <div className="max-w-6xl mx-auto p-8">

        <Header />

        <ResumeUpload
          resume={resume}
          setResume={setResume}
          jobDescription={jobDescription}
          setJobDescription={setJobDescription}
          analyzeResume={analyzeResume}
        />

        <ATSResult result={result} />

        <InterviewQuestions questions={questions} />

      </div>

    </div>
  );
}

export default App;