"use client";

import { useEffect, useState } from "react";

interface GapItem {
    skill: string;
    current_level: string;
    required_level: string;
    gap: string;
}

interface Recommendation {
    area: string;
    suggestion: string;
    priority: string;
}

export default function RoadmapPage() {
    const [analysis, setAnalysis] = useState<any>(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [roleName, setRoleName] = useState("Software Developer");
    const [analyzing, setAnalyzing] = useState(false);

    useEffect(() => {
        setLoading(false);
    }, []);

    const handleAnalyze = async () => {
        setAnalyzing(true);
        setError("");
        try {
            const token = localStorage.getItem("token");

            // First, get the student profile to get the student_id
            const profileRes = await fetch("http://localhost:8000/students/me", {
                headers: { Authorization: `Bearer ${token}` },
            });

            if (!profileRes.ok) {
                throw new Error("Please create your profile first before running analysis.");
            }

            const profileData = await profileRes.json();

            // Run analysis
            const res = await fetch(
                `http://localhost:8000/analysis/readiness/${profileData.id}?role_name=${encodeURIComponent(roleName)}`,
                {
                    method: "POST",
                    headers: { Authorization: `Bearer ${token}` },
                }
            );

            if (!res.ok) {
                const data = await res.json();
                throw new Error(data.detail || "Analysis failed");
            }

            const data = await res.json();
            setAnalysis(data);
        } catch (err: any) {
            setError(err.message);
        } finally {
            setAnalyzing(false);
        }
    };

    const getPriorityColor = (priority: string) => {
        switch (priority?.toLowerCase()) {
            case "high": return "bg-red-100 text-red-700 border-red-200";
            case "medium": return "bg-yellow-100 text-yellow-700 border-yellow-200";
            case "low": return "bg-green-100 text-green-700 border-green-200";
            default: return "bg-gray-100 text-gray-700 border-gray-200";
        }
    };

    return (
        <div className="space-y-6">
            <h2 className="text-3xl font-bold text-gray-800">Career Roadmap</h2>

            {/* Role Selection & Analyze */}
            <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                <h3 className="text-lg font-semibold text-gray-700 mb-4">Analyze Your Readiness</h3>
                <div className="flex gap-4 items-end">
                    <div className="flex-1">
                        <label className="block text-sm font-medium text-gray-700 mb-1">Target Role</label>
                        <select
                            value={roleName}
                            onChange={(e) => setRoleName(e.target.value)}
                            className="w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                        >
                            <option value="Software Developer">Software Developer</option>
                            <option value="Data Analyst">Data Analyst</option>
                            <option value="Full Stack Developer">Full Stack Developer</option>
                            <option value="DevOps Engineer">DevOps Engineer</option>
                            <option value="Machine Learning Engineer">Machine Learning Engineer</option>
                        </select>
                    </div>
                    <button
                        onClick={handleAnalyze}
                        disabled={analyzing}
                        className="bg-blue-600 text-white px-6 py-2 rounded-md hover:bg-blue-700 transition font-medium disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                        {analyzing ? "Analyzing..." : "Run Analysis"}
                    </button>
                </div>
            </div>

            {error && <p className="text-red-500 bg-red-50 p-3 rounded-md">{error}</p>}

            {analysis && (
                <div className="space-y-6">
                    {/* Readiness Score */}
                    <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                        <h3 className="text-lg font-semibold text-gray-700 mb-4">Readiness Score</h3>
                        <div className="flex items-center gap-6">
                            <div className="text-center">
                                <p className="text-5xl font-bold text-blue-600">
                                    {typeof analysis.readiness_score === "object"
                                        ? analysis.readiness_score.overall_score ?? analysis.readiness_score.score ?? "N/A"
                                        : analysis.readiness_score}%
                                </p>
                                <p className="text-sm text-gray-500 mt-1">for {analysis.role}</p>
                            </div>
                            <div className="flex-1">
                                <div className="w-full bg-gray-200 rounded-full h-4">
                                    <div
                                        className="bg-blue-600 h-4 rounded-full transition-all duration-500"
                                        style={{
                                            width: `${typeof analysis.readiness_score === "object"
                                                ? analysis.readiness_score.overall_score ?? analysis.readiness_score.score ?? 0
                                                : analysis.readiness_score}%`,
                                        }}
                                    ></div>
                                </div>
                            </div>
                        </div>
                    </div>

                    {/* Gap Analysis */}
                    {analysis.gap_analysis && (
                        <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                            <h3 className="text-lg font-semibold text-gray-700 mb-4">Skill Gap Analysis</h3>
                            {Array.isArray(analysis.gap_analysis) && analysis.gap_analysis.length > 0 ? (
                                <div className="space-y-3">
                                    {analysis.gap_analysis.map((gap: any, index: number) => (
                                        <div key={index} className="flex justify-between items-center border-b border-gray-100 pb-3 last:border-0">
                                            <div>
                                                <p className="font-medium text-gray-800">{gap.skill || gap.area || `Skill ${index + 1}`}</p>
                                                <p className="text-xs text-gray-500">
                                                    Current: {gap.current_level || "N/A"} → Required: {gap.required_level || "N/A"}
                                                </p>
                                            </div>
                                            <span className="text-sm font-medium text-orange-600 bg-orange-50 px-3 py-1 rounded-full">
                                                {gap.gap || gap.status || "Gap"}
                                            </span>
                                        </div>
                                    ))}
                                </div>
                            ) : (
                                <p className="text-gray-400">
                                    {typeof analysis.gap_analysis === "string"
                                        ? analysis.gap_analysis
                                        : "No gaps identified."}
                                </p>
                            )}
                        </div>
                    )}

                    {/* Recommendations */}
                    {analysis.recommendations && (
                        <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                            <h3 className="text-lg font-semibold text-gray-700 mb-4">Recommendations</h3>
                            {Array.isArray(analysis.recommendations) && analysis.recommendations.length > 0 ? (
                                <div className="space-y-3">
                                    {analysis.recommendations.map((rec: any, index: number) => (
                                        <div
                                            key={index}
                                            className={`border p-4 rounded-md ${getPriorityColor(rec.priority)}`}
                                        >
                                            <div className="flex justify-between items-start">
                                                <div>
                                                    <p className="font-semibold">{rec.area || rec.title || `Recommendation ${index + 1}`}</p>
                                                    <p className="text-sm mt-1">{rec.suggestion || rec.description || ""}</p>
                                                </div>
                                                {rec.priority && (
                                                    <span className="text-xs font-medium uppercase px-2 py-1 rounded">
                                                        {rec.priority}
                                                    </span>
                                                )}
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            ) : (
                                <p className="text-gray-400">
                                    {typeof analysis.recommendations === "string"
                                        ? analysis.recommendations
                                        : "No recommendations yet."}
                                </p>
                            )}
                        </div>
                    )}
                </div>
            )}

            {!analysis && !error && (
                <div className="bg-white p-12 rounded-lg shadow-sm border border-gray-100 text-center">
                    <p className="text-gray-400 text-lg">Select a target role and click "Run Analysis" to see your career roadmap.</p>
                </div>
            )}
        </div>
    );
}
