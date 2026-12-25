
import { useEffect, useState } from "react";
import { checkBackend, startResearch, submitReview } from "./api";
import MarkdownRenderer from "./MarkdownRenderer";
function App() {
  const [activePage, setActivePage] = useState("Dashboard");

  const [isBackendOnline, setIsBackendOnline] = useState(false);
  const [backendChecking, setBackendChecking] = useState(true);

  const [topic, setTopic] = useState("");
  const [researchResult, setResearchResult] = useState(null);

  const [loading, setLoading] = useState(false);
  const [reviewLoading, setReviewLoading] = useState(false);

  const [error, setError] = useState("");
  const [feedback, setFeedback] = useState("");

  // Check backend connection
  useEffect(() => {
    checkBackend()
      .then(() => setIsBackendOnline(true))
      .catch(() => setIsBackendOnline(false))
      .finally(() => setBackendChecking(false));
  }, []);

  // Navigation
  const menuItems = [
    { name: "Dashboard", icon: "⌂" },
    { name: "AI Research", icon: "✧" },
    { name: "Data Analytics", icon: "▦" },
    { name: "Reports", icon: "▤" },
  ];

  // Dashboard statistics (sample display values)
  const stats = [
    { title: "Research Projects", value: "12", icon: "✧" },
    { title: "Datasets Analyzed", value: "08", icon: "▦" },
    { title: "Reports Generated", value: "15", icon: "▤" },
  ];

  // Start research
  async function handleResearch(event) {
    event.preventDefault();

    if (topic.trim().length < 3) {
      setError("Please enter at least 3 characters.");
      return;
    }

    setLoading(true);
    setError("");
    setResearchResult(null);
    setFeedback("");

    try {
      const result = await startResearch(topic.trim());
      setResearchResult(result);
    } catch (err) {
      setError(err.message || "Research request failed.");
    } finally {
      setLoading(false);
    }
  }

  // Submit human review
  async function handleReview(approved) {
    if (!researchResult?.thread_id) {
      setError("Research thread ID is missing.");
      return;
    }

    setReviewLoading(true);
    setError("");

    try {
      const result = await submitReview(
        researchResult.thread_id,
        approved,
        feedback
      );

      setResearchResult(result);
      setFeedback("");
    } catch (err) {
      setError(err.message || "Review submission failed.");
    } finally {
      setReviewLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-[#f8f9fc] text-slate-800 md:flex">

      {/* Sidebar */}
      <aside className="w-full md:w-64 bg-white border-r border-slate-200 p-6 md:min-h-screen">

        <div className="mb-12">
          <h1 className="text-2xl font-bold tracking-tight text-indigo-600">
            AgentSphere<span className="text-slate-800">.</span>
          </h1>

          <p className="text-xs text-slate-400 mt-2">
            AI-Powered Data Intelligence
          </p>
        </div>

        <p className="text-xs font-semibold text-slate-400 uppercase tracking-widest mb-4">
          Workspace
        </p>

        <nav className="space-y-2">
          {menuItems.map((item) => (
            <button
              key={item.name}
              onClick={() => setActivePage(item.name)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-medium transition ${
                activePage === item.name
                  ? "bg-indigo-50 text-indigo-600"
                  : "text-slate-500 hover:bg-slate-50"
              }`}
            >
              <span className="text-xl">{item.icon}</span>
              {item.name}
            </button>
          ))}
        </nav>

        <div className="mt-12 pt-6 border-t border-slate-100">
          <p className="text-xs text-slate-400 uppercase tracking-widest">
            Project
          </p>

          <p className="text-sm font-medium mt-3">
            AgentSphere v1.0
          </p>

          <p className="text-xs text-slate-400 mt-1">
            Multi-Agent Intelligence
          </p>
        </div>

        <div className="mt-10 bg-indigo-50 rounded-xl p-4">
          <p className="text-sm font-semibold text-indigo-700">
            Need assistance?
          </p>

          <p className="text-xs text-slate-500 mt-2">
            Your intelligent workspace is ready.
          </p>
        </div>

      </aside>

      {/* Main Content */}
      <main className="flex-1 min-w-0 p-5 md:p-10">

        {/* Header */}
        <header className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-10">

          <div>
            <p className="text-sm text-slate-400">
              Workspace / {activePage}
            </p>

            <h2 className="text-2xl font-bold mt-2">
              {activePage}
            </h2>

            <p className="text-sm text-slate-500 mt-1">
              Welcome to your intelligent workspace.
            </p>

            {/* Backend Status */}
            <div className="flex items-center gap-2 mt-3">
              <span
                className={`w-2.5 h-2.5 rounded-full ${
                  backendChecking
                    ? "bg-amber-400"
                    : isBackendOnline
                      ? "bg-green-500"
                      : "bg-red-500"
                }`}
              />

              <span className="text-sm text-slate-500">
                Backend:{" "}
                {backendChecking
                  ? "Checking..."
                  : isBackendOnline
                    ? "Connected"
                    : "Disconnected"}
              </span>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <div className="text-right">
              <p className="text-sm font-semibold">Admin</p>
              <p className="text-xs text-slate-400">Workspace User</p>
            </div>

            <div className="w-10 h-10 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center font-semibold">
              A
            </div>
          </div>

        </header>

        {/* Dashboard */}
        {activePage === "Dashboard" && (
          <>
            <section className="bg-white border border-slate-200 rounded-2xl p-7 md:p-9 mb-8">

              <p className="text-sm font-medium text-indigo-600 mb-3">
                YOUR INTELLIGENCE WORKSPACE
              </p>

              <h3 className="text-2xl md:text-3xl font-bold max-w-2xl leading-snug">
                Turn information into meaningful intelligence.
              </h3>

              <p className="text-slate-500 text-sm mt-4 max-w-2xl leading-6">
                Research topics, analyze datasets, verify information
                and generate meaningful reports using AgentSphere's
                multi-agent intelligence platform.
              </p>

              <button
                onClick={() => setActivePage("AI Research")}
                className="mt-6 bg-indigo-600 hover:bg-indigo-700 text-white px-5 py-3 rounded-xl text-sm font-medium"
              >
                Start Research →
              </button>

            </section>

            <h3 className="font-semibold text-lg mb-5">
              Overview
            </h3>

            <section className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-5 mb-10">

              {stats.map((stat) => (
                <div
                  key={stat.title}
                  className="bg-white border border-slate-200 rounded-2xl p-6 hover:shadow-md transition"
                >
                  <div className="flex justify-between items-center">
                    <p className="text-sm text-slate-500">
                      {stat.title}
                    </p>

                    <span className="w-9 h-9 rounded-lg bg-indigo-50 text-indigo-600 flex items-center justify-center text-lg">
                      {stat.icon}
                    </span>
                  </div>

                  <h3 className="text-3xl font-bold mt-5">
                    {stat.value}
                  </h3>
                </div>
              ))}

            </section>

            <h3 className="font-semibold text-lg mb-5">
              Quick Actions
            </h3>

            <section className="grid grid-cols-1 lg:grid-cols-2 gap-5">

              <button
                onClick={() => setActivePage("AI Research")}
                className="text-left bg-white border border-slate-200 rounded-2xl p-6 hover:border-indigo-300 hover:shadow-md transition"
              >
                <div className="w-11 h-11 rounded-xl bg-indigo-50 text-indigo-600 flex items-center justify-center text-xl">
                  ✧
                </div>

                <h4 className="font-semibold mt-5">
                  AI Research
                </h4>

                <p className="text-sm text-slate-500 mt-2 leading-6">
                  Discover information, verify sources and create
                  structured research reports.
                </p>

                <p className="text-sm text-indigo-600 font-medium mt-5">
                  Explore Research →
                </p>
              </button>

              <button
                onClick={() => setActivePage("Data Analytics")}
                className="text-left bg-white border border-slate-200 rounded-2xl p-6 hover:border-indigo-300 hover:shadow-md transition"
              >
                <div className="w-11 h-11 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center text-xl">
                  ▦
                </div>

                <h4 className="font-semibold mt-5">
                  Data Analytics
                </h4>

                <p className="text-sm text-slate-500 mt-2 leading-6">
                  Upload datasets, perform exploratory analysis
                  and discover useful insights.
                </p>

                <p className="text-sm text-blue-600 font-medium mt-5">
                  Explore Analytics →
                </p>
              </button>

            </section>
          </>
        )}

        {/* AI Research */}
        {activePage === "AI Research" && (
          <section className="bg-white border border-slate-200 rounded-2xl p-6 md:p-9">

            <p className="text-sm font-medium text-indigo-600 mb-2">
              MULTI-AGENT RESEARCH
            </p>

            <h3 className="text-xl font-bold">
              Start a new research task
            </h3>

            <p className="text-sm text-slate-500 mt-2 mb-6">
              Enter a topic to start the AgentSphere research workflow.
            </p>

            <form onSubmit={handleResearch}>

              <label className="block text-sm font-medium mb-2">
                Research Topic
              </label>

              <textarea
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                placeholder="Example: Latest developments in Generative AI"
                rows={4}
                className="w-full border border-slate-200 rounded-xl p-4 text-sm outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100"
              />

              <button
                type="submit"
                disabled={loading || !isBackendOnline}
                className="mt-4 bg-indigo-600 hover:bg-indigo-700 disabled:bg-slate-300 text-white px-6 py-3 rounded-xl text-sm font-medium"
              >
                {loading ? "Researching..." : "Start Research →"}
              </button>

            </form>

            {error && (
              <p className="mt-4 text-sm text-red-600">
                {error}
              </p>
            )}

            {/* Research Result */}
            {researchResult && (
              <div className="mt-8 border-t border-slate-200 pt-6">

                <h4 className="font-semibold text-lg mb-3">
                  Research Status
                </h4>

                <p className="text-sm text-slate-600">
                  Status: <strong>{researchResult.status}</strong>
                </p>

                <p className="text-sm text-slate-600 mt-2">
                  Topic: {researchResult.topic}
                </p>

                
               {researchResult.verification && (
                 <div className="mt-6 bg-white border border-slate-200 rounded-xl p-5">
                 <h5 className="font-semibold text-lg mb-4 text-slate-800">
                 Verification Report
                 </h5>

                <MarkdownRenderer content={researchResult.verification} />
                </div>
                )}


                {/* Human Approval */}
                {researchResult.status === "awaiting_approval" && (
                  <div className="mt-6">

                    <p className="text-sm font-medium mb-2">
                      Human Review Required
                    </p>

                    <textarea
                      value={feedback}
                      onChange={(e) => setFeedback(e.target.value)}
                      placeholder="Enter feedback if revision is needed..."
                      rows={3}
                      className="w-full border border-slate-200 rounded-xl p-3 text-sm outline-none focus:border-indigo-500"
                    />

                    <div className="flex gap-3 mt-3">

                      <button
                        type="button"
                        disabled={reviewLoading}
                        onClick={() => handleReview(true)}
                        className="bg-green-600 hover:bg-green-700 disabled:bg-slate-300 text-white px-5 py-2.5 rounded-lg text-sm"
                      >
                        {reviewLoading ? "Submitting..." : "Approve"}
                      </button>

                      <button
                        type="button"
                        disabled={reviewLoading}
                        onClick={() => handleReview(false)}
                        className="bg-red-500 hover:bg-red-600 disabled:bg-slate-300 text-white px-5 py-2.5 rounded-lg text-sm"
                      >
                        {reviewLoading ? "Submitting..." : "Request Revision"}
                      </button>

                    </div>
                  </div>
                )}

                
                      {researchResult.status === "completed" && (
                      <div className="mt-6">
                      <h5 className="font-semibold text-lg mb-3">
                      Final Research Report
                      </h5>

                    <div className="bg-white border border-slate-200 rounded-xl p-5 md:p-7">
                    <MarkdownRenderer content={researchResult.final_report} />
                     </div>
                     </div>
                      )}

                

                {researchResult.status === "rejected_or_stopped" && (
                  <p className="mt-5 text-sm text-amber-700">
                    Workflow stopped. Feedback: {researchResult.feedback}
                  </p>
                )}

              </div>
            )}

          </section>
        )}

        {/* Data Analytics */}
        {activePage === "Data Analytics" && (
          <section className="bg-white border border-slate-200 rounded-2xl p-8">

            <h3 className="text-xl font-semibold">
              Data Analytics
            </h3>

            <p className="text-sm text-slate-500 mt-3">
              Dataset upload, cleaning, exploratory data analysis
              and visualizations will be developed here.
            </p>

          </section>
        )}

        {/* Reports */}
        {activePage === "Reports" && (
          <section className="bg-white border border-slate-200 rounded-2xl p-8">

            <h3 className="text-xl font-semibold">
              Reports
            </h3>

            <p className="text-sm text-slate-500 mt-3">
              Your generated research reports will be displayed here.
            </p>

          </section>
        )}

        {/* Footer */}
        <footer className="mt-12 pt-6 border-t border-slate-200">
          <p className="text-xs text-slate-400 text-center">
            © 2026 AgentSphere. Multi-Agent Data Intelligence Platform.
          </p>
        </footer>

      </main>
    </div>
  );
}

export default App;
