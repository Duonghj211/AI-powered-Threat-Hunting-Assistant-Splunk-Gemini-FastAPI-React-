import { useState } from "react";

import Header from "./components/Header";
import QueryForm from "./components/QueryForm";
import ResultBox from "./components/ResultBox";

function App() {

  const [question,
    setQuestion] =
    useState("");

  const [platform,
    setPlatform] =
    useState("KQL");

  const [result,
    setResult] =
    useState("");

  const [loading,
    setLoading] =
    useState(false);

  const generateQuery =
    async () => {

      if (!question.trim())
        return;

      try {

        setLoading(true);

        const response =
          await fetch(
            "http://localhost:8001/generate",
            {
              method: "POST",

              headers: {
                "Content-Type":
                  "application/json"
              },

              body:
                JSON.stringify({
                  question,
                  platform
                })
            }
          );

        const data =
          await response.json();

        setResult(
          data.query
        );

      } catch (error) {

        setResult(
          "Cannot connect backend."
        );

      } finally {

        setLoading(false);
      }
    };

  return (

    <div className="min-h-screen bg-slate-100">

      <div className="max-w-6xl mx-auto p-8">

        <Header />

        <QueryForm

          question={question}

          setQuestion={setQuestion}

          platform={platform}

          setPlatform={setPlatform}

          generateQuery={generateQuery}

          loading={loading}

        />

        <ResultBox
          result={result}
        />

      </div>

    </div>
  );
}

export default App;