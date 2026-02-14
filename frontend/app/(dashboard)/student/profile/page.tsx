"use client";

import { useEffect, useState } from "react";

export default function ProfilePage() {
    const [profile, setProfile] = useState<any>(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    // Form states for creating profile
    const [batch, setBatch] = useState("");
    const [department, setDepartment] = useState("");
    const [section, setSection] = useState("");
    const [enrollmentNumber, setEnrollmentNumber] = useState("");
    const [githubUrl, setGithubUrl] = useState("");
    const [leetcodeUrl, setLeetcodeUrl] = useState("");
    const [resumeFile, setResumeFile] = useState<File | null>(null);
    const [showForm, setShowForm] = useState(false);

    useEffect(() => {
        fetchProfile();
    }, []);

    const fetchProfile = async () => {
        try {
            const token = localStorage.getItem("token");
            const res = await fetch("http://localhost:8000/students/me", {
                headers: { Authorization: `Bearer ${token}` },
            });

            if (res.status === 404) {
                setShowForm(true);
                setLoading(false);
                return;
            }

            if (!res.ok) throw new Error("Failed to fetch profile");

            const data = await res.json();
            setProfile(data);
        } catch (err: any) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    const handleCreateProfile = async (e: React.FormEvent) => {
        e.preventDefault();
        try {
            const token = localStorage.getItem("token");

            // 1. Create Profile
            const profileRes = await fetch("http://localhost:8000/students/profile", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    Authorization: `Bearer ${token}`,
                },
                body: JSON.stringify({
                    batch,
                    department,
                    section: section || null,
                    enrollment_number: enrollmentNumber,
                    github_url: githubUrl || null,
                    leetcode_url: leetcodeUrl || null,
                }),
            });

            if (!profileRes.ok) {
                const data = await profileRes.json();
                throw new Error(data.detail || "Failed to create profile");
            }

            // 2. Upload Resume if file exists
            if (resumeFile) {
                const formData = new FormData();
                formData.append("file", resumeFile);

                const uploadRes = await fetch("http://localhost:8000/students/resume/upload", {
                    method: "POST",
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                    body: formData,
                });

                if (!uploadRes.ok) {
                    const uploadData = await uploadRes.json();
                    console.error("Resume upload failed:", uploadData.detail);
                }
            }

            // Refresh profile data
            await fetchProfile();
            setShowForm(false);
        } catch (err: any) {
            setError(err.message);
        }
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
            </div>
        );
    }

    if (showForm && !profile) {
        return (
            <div className="space-y-6">
                <h2 className="text-3xl font-bold text-gray-800">Create Your Profile</h2>
                {error && <p className="text-red-500 bg-red-50 p-3 rounded-md">{error}</p>}
                <form onSubmit={handleCreateProfile} className="bg-white p-6 rounded-lg shadow-sm border border-gray-100 space-y-4 max-w-lg">
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Batch *</label>
                        <input
                            type="text"
                            value={batch}
                            onChange={(e) => setBatch(e.target.value)}
                            placeholder="e.g. 2024"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                            required
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Department *</label>
                        <input
                            type="text"
                            value={department}
                            onChange={(e) => setDepartment(e.target.value)}
                            placeholder="e.g. Computer Science"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                            required
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Section</label>
                        <input
                            type="text"
                            value={section}
                            onChange={(e) => setSection(e.target.value)}
                            placeholder="e.g. A"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Enrollment Number *</label>
                        <input
                            type="text"
                            value={enrollmentNumber}
                            onChange={(e) => setEnrollmentNumber(e.target.value)}
                            placeholder="e.g. EN2024001"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                            required
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">GitHub Profile URL</label>
                        <input
                            type="url"
                            value={githubUrl}
                            onChange={(e) => setGithubUrl(e.target.value)}
                            placeholder="https://github.com/yourusername"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">LeetCode Profile URL</label>
                        <input
                            type="url"
                            value={leetcodeUrl}
                            onChange={(e) => setLeetcodeUrl(e.target.value)}
                            placeholder="https://leetcode.com/yourusername"
                            className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-blue-500 focus:outline-none"
                        />
                    </div>
                    <div>
                        <label className="block text-sm font-medium text-gray-700">Resume (PDF format) *</label>
                        <input
                            type="file"
                            accept=".pdf"
                            onChange={(e) => setResumeFile(e.target.files?.[0] || null)}
                            className="mt-1 block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
                            required
                        />
                    </div>
                    <button
                        type="submit"
                        className="w-full bg-blue-600 text-white py-2 rounded-md hover:bg-blue-700 transition font-medium"
                    >
                        Create Profile
                    </button>
                </form>
            </div>
        );
    }

    return (
        <div className="space-y-6">
            <h2 className="text-3xl font-bold text-gray-800">Student Profile</h2>
            {error && <p className="text-red-500 bg-red-50 p-3 rounded-md">{error}</p>}

            {profile && (
                <div className="space-y-6">
                    {/* Basic Info */}
                    <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                        <h3 className="text-lg font-semibold text-gray-700 mb-4">Basic Information</h3>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <span className="text-sm text-gray-500">Batch</span>
                                <p className="font-medium text-gray-800">{profile.batch}</p>
                            </div>
                            <div>
                                <span className="text-sm text-gray-500">Department</span>
                                <p className="font-medium text-gray-800">{profile.department}</p>
                            </div>
                            <div>
                                <span className="text-sm text-gray-500">Section</span>
                                <p className="font-medium text-gray-800">{profile.section || "N/A"}</p>
                            </div>
                            <div>
                                <span className="text-sm text-gray-500">Enrollment Number</span>
                                <p className="font-medium text-gray-800">{profile.enrollment_number}</p>
                            </div>
                            <div>
                                <span className="text-sm text-gray-500">GitHub Profile</span>
                                <p className="truncate">
                                    {profile.github_url ? (
                                        <a href={profile.github_url} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">
                                            {profile.github_url}
                                        </a>
                                    ) : "N/A"}
                                </p>
                            </div>
                            <div>
                                <span className="text-sm text-gray-500">LeetCode Profile</span>
                                <p className="truncate">
                                    {profile.leetcode_url ? (
                                        <a href={profile.leetcode_url} target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">
                                            {profile.leetcode_url}
                                        </a>
                                    ) : "N/A"}
                                </p>
                            </div>
                            <div>
                                <span className="text-sm text-gray-500">Resume</span>
                                <p>
                                    {profile.resume_link ? (
                                        <a href={`http://localhost:8000${profile.resume_link}`} target="_blank" rel="noopener noreferrer" className="inline-flex items-center text-blue-600 hover:underline">
                                            <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                                            </svg>
                                            Download Resume
                                        </a>
                                    ) : "N/A"}
                                </p>
                            </div>
                        </div>
                    </div>

                    {/* Academic Record */}
                    <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                        <h3 className="text-lg font-semibold text-gray-700 mb-4">Academic Record</h3>
                        {profile.academic_record ? (
                            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                                <div className="text-center">
                                    <span className="text-sm text-gray-500">CGPA</span>
                                    <p className="text-2xl font-bold text-blue-600">{profile.academic_record.cgpa}</p>
                                </div>
                                <div className="text-center">
                                    <span className="text-sm text-gray-500">10th Marks</span>
                                    <p className="text-2xl font-bold text-green-600">{profile.academic_record.tenth_marks}%</p>
                                </div>
                                <div className="text-center">
                                    <span className="text-sm text-gray-500">12th Marks</span>
                                    <p className="text-2xl font-bold text-green-600">{profile.academic_record.twelfth_marks}%</p>
                                </div>
                                <div className="text-center">
                                    <span className="text-sm text-gray-500">Backlogs</span>
                                    <p className="text-2xl font-bold text-red-500">{profile.academic_record.backlogs}</p>
                                </div>
                            </div>
                        ) : (
                            <p className="text-gray-400">No academic record added yet.</p>
                        )}
                    </div>

                    {/* Technical Skills */}
                    <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                        <h3 className="text-lg font-semibold text-gray-700 mb-4">Technical Skills</h3>
                        {profile.technical_skills && profile.technical_skills.length > 0 ? (
                            <div className="flex flex-wrap gap-2">
                                {profile.technical_skills.map((skill: any) => (
                                    <span
                                        key={skill.id}
                                        className="bg-blue-50 text-blue-700 px-3 py-1 rounded-full text-sm font-medium"
                                    >
                                        {skill.skill_name} — {skill.proficiency_level}
                                    </span>
                                ))}
                            </div>
                        ) : (
                            <p className="text-gray-400">No technical skills added yet.</p>
                        )}
                    </div>

                    {/* Projects */}
                    <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                        <h3 className="text-lg font-semibold text-gray-700 mb-4">Projects</h3>
                        {profile.projects && profile.projects.length > 0 ? (
                            <div className="space-y-3">
                                {profile.projects.map((project: any) => (
                                    <div key={project.id} className="border border-gray-200 p-4 rounded-md">
                                        <h4 className="font-semibold text-gray-800">{project.title}</h4>
                                        <p className="text-sm text-gray-600 mt-1">{project.description}</p>
                                        <p className="text-xs text-gray-500 mt-2">Tech: {project.tech_stack}</p>
                                        {project.github_link && (
                                            <a href={project.github_link} target="_blank" rel="noopener noreferrer" className="text-xs text-blue-600 hover:underline mt-1 inline-block">
                                                GitHub →
                                            </a>
                                        )}
                                    </div>
                                ))}
                            </div>
                        ) : (
                            <p className="text-gray-400">No projects added yet.</p>
                        )}
                    </div>
                </div>
            )}
        </div>
    );
}
