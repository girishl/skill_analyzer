"use client";

import { useEffect, useState } from "react";

export default function StudentDashboard() {
    const [profile, setProfile] = useState<any>(null);

    useEffect(() => {
        // Mock data for initial render or fetch from API
        // const fetchProfile = async () => { ... }
        setProfile({
            name: "Student",
            batch: "2024",
            readiness: 75
        });
    }, []);

    return (
        <div className="space-y-6">
            <h2 className="text-3xl font-bold text-gray-800">Student Dashboard</h2>

            {/* Overview Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                    <h3 className="text-sm font-medium text-gray-500">Overall Readiness</h3>
                    <p className="text-3xl font-bold text-blue-600 mt-2">75%</p>
                    <span className="text-xs text-green-600 bg-green-50 px-2 py-1 rounded-full mt-2 inline-block">High Confidence</span>
                </div>

                <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                    <h3 className="text-sm font-medium text-gray-500">Pending Actions</h3>
                    <p className="text-3xl font-bold text-orange-500 mt-2">3</p>
                    <span className="text-xs text-gray-500 mt-2 inline-block">2 assignments, 1 mock</span>
                </div>

                <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
                    <h3 className="text-sm font-medium text-gray-500">Target Role</h3>
                    <p className="text-2xl font-bold text-gray-800 mt-2">Full Stack Dev</p>
                </div>
            </div>

            {/* Charts / Detailed Sections Placeholder */}
            <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-100 h-64 flex items-center justify-center">
                <p className="text-gray-400">Skill Radar Chart Coming Soon</p>
            </div>
        </div>
    );
}
