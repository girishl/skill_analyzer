import Link from "next/link";

export default function DashboardLayout({
    children,
}: {
    children: React.ReactNode;
}) {
    return (
        <div className="flex h-screen bg-gray-100">
            {/* Sidebar */}
            <aside className="w-64 bg-white shadow-md flex flex-col">
                <div className="p-6">
                    <h1 className="text-xl font-bold text-blue-600">Skill Analyzer</h1>
                </div>
                <nav className="flex-1 px-4 space-y-2">
                    <Link href="/student" className="block px-4 py-2 text-gray-700 hover:bg-blue-50 rounded-md">
                        Dashboard
                    </Link>
                    <Link href="/student/profile" className="block px-4 py-2 text-gray-700 hover:bg-blue-50 rounded-md">
                        Profile
                    </Link>
                    <Link href="/student/roadmap" className="block px-4 py-2 text-gray-700 hover:bg-blue-50 rounded-md">
                        Roadmap
                    </Link>
                </nav>
                <div className="p-4 border-t">
                    <button className="w-full text-left px-4 py-2 text-red-600 hover:bg-red-50 rounded-md">
                        Logout
                    </button>
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 overflow-y-auto p-8">
                {children}
            </main>
        </div>
    );
}
