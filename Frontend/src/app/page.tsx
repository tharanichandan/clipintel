"use client";

import { useState } from "react";

export default function Home() {
  const [youtubeUrl, setYoutubeUrl] = useState("");
  const [instagramUrl, setInstagramUrl] = useState("");

  const [result, setResult] = useState<any>(null);

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const [loading, setLoading] = useState(false);
  const [chatLoading, setChatLoading] = useState(false);

  const analyzeVideos = async () => {
    try {
      setLoading(true);

      const response = await fetch(
        "http://127.0.0.1:8000/analyze",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            youtube_url: youtubeUrl,
            instagram_url: instagramUrl,
          }),
        }
      );

      const data = await response.json();

      console.log(data);

      setResult(data);
    } catch (error) {
      console.error(error);
      alert("Backend connection failed");
    } finally {
      setLoading(false);
    }
  };

  const askAI = async () => {
    try {
      setChatLoading(true);

      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            question: question,
          }),
        }
      );

      const data = await response.json();

      console.log(data);

      setAnswer(data.answer);
    } catch (error) {
      console.error(error);
      alert("Chat failed");
    } finally {
      setChatLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="max-w-7xl mx-auto p-8">

        {/* Header */}
        <div className="mb-10">
          <h1 className="text-6xl font-extrabold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
            ClipIntel
          </h1>

          <p className="text-slate-400 mt-2 text-lg">
            AI-powered YouTube & Instagram Content Intelligence
          </p>
        </div>

        {/* Analyze Section */}
        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 mb-8">

          <h2 className="text-2xl font-bold mb-4">
            Analyze Content
          </h2>

          <div className="space-y-4">

            <input
              type="text"
              placeholder="Paste YouTube URL..."
              value={youtubeUrl}
              onChange={(e) => setYoutubeUrl(e.target.value)}
              className="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-3"
            />

            <input
              type="text"
              placeholder="Paste Instagram Reel URL..."
              value={instagramUrl}
              onChange={(e) => setInstagramUrl(e.target.value)}
              className="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-3"
            />

            <button
              onClick={analyzeVideos}
              disabled={loading}
              className="bg-blue-600 hover:bg-blue-700 px-6 py-3 rounded-lg font-semibold"
            >
              {loading ? "Analyzing..." : "Analyze Videos"}
            </button>

          </div>
        </div>

        {/* Video Cards */}
        {result && (
          <div className="grid md:grid-cols-2 gap-6 mb-8">

            {/* Video A */}
            <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6">

              <h2 className="text-3xl font-bold mb-4">
                Video A
              </h2>

              <div className="space-y-3">

                <p>
                  <strong>Title:</strong> {result.youtube?.title}
                </p>

                <p>
                  <strong>Views:</strong> {result.youtube?.views}
                </p>

                <p>
                  <strong>Likes:</strong> {result.youtube?.likes}
                </p>

                <p>
                  <strong>Comments:</strong> {result.youtube?.comments}
                </p>

                <p>
                  <strong>Engagement:</strong>{" "}
                  {result.youtube?.engagement_rate}%
                </p>

              </div>
            </div>

            {/* Video B */}
            <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6">

              <h2 className="text-3xl font-bold mb-4">
                Video B
              </h2>

              <div className="space-y-3">

                <p>
                  <strong>Title:</strong> {result.instagram?.title}
                </p>

                <p>
                  <strong>Creator:</strong> {result.instagram?.creator}
                </p>

                <p>
                  <strong>Likes:</strong> {result.instagram?.likes}
                </p>

                <p>
                  <strong>Comments:</strong> {result.instagram?.comments}
                </p>

              </div>
            </div>

          </div>
        )}

        {/* AI Chat */}
        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6">

          <h2 className="text-3xl font-bold mb-4">
            AI Chat Assistant
          </h2>

          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask a question about the videos..."
            className="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-3 mb-4"
          />

          <button
            onClick={askAI}
            disabled={chatLoading}
            className="bg-emerald-600 hover:bg-emerald-700 px-6 py-3 rounded-lg font-semibold"
          >
            {chatLoading ? "Thinking..." : "Ask AI"}
          </button>

          {answer && (
            <div className="mt-6 bg-slate-800 rounded-xl p-4">

              <h3 className="font-bold text-xl mb-2">
                AI Answer
              </h3>

              <p className="text-slate-300 whitespace-pre-wrap">
                {answer}
              </p>

            </div>
          )}

        </div>

      </div>
    </main>
  );
}