import React from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { 
  CheckSquare, 
  BarChart2, 
  User, 
  Shield, 
  LogOut 
} from "lucide-react";

export default function Navbar({ currentUser }) {
  const location = useLocation();
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    sessionStorage.removeItem("access_token");
    sessionStorage.removeItem("refresh_token");
    navigate("/login");
  };

  const navLinks = [
    { name: "Tasks", path: "/dashboard", icon: CheckSquare },
    { name: "Analytics", path: "/analytics", icon: BarChart2 },
    { name: "Profile", path: "/profile", icon: User },
  ];

  if (currentUser?.role === "admin") {
    navLinks.push({ name: "Admin Portal", path: "/admin", icon: Shield });
  }

  return (
    <header className="bg-white border-b border-slate-200 sticky top-0 z-30 shadow-xs">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
        {/* Brand */}
        <div className="flex items-center gap-8">
          <Link to="/dashboard" className="flex items-center gap-2.5 group">
            <div className="w-9 h-9 rounded-xl bg-indigo-600 flex items-center justify-center font-bold text-white shadow-md shadow-indigo-200 group-hover:bg-indigo-700 transition">
              TF
            </div>
            <span className="font-bold text-lg text-slate-800 tracking-tight">
              TaskFlow
            </span>
          </Link>

          {/* Navigation Items */}
          <nav className="hidden md:flex items-center gap-1">
            {navLinks.map((link) => {
              const Icon = link.icon;
              const isActive = location.pathname === link.path;
              return (
                <Link
                  key={link.path}
                  to={link.path}
                  className={`flex items-center gap-2 px-3.5 py-2 rounded-lg text-sm font-medium transition ${
                    isActive
                      ? "bg-indigo-50 text-indigo-700 font-semibold"
                      : "text-slate-600 hover:text-slate-900 hover:bg-slate-100"
                  }`}
                >
                  <Icon className={`w-4 h-4 ${isActive ? "text-indigo-600" : "text-slate-500"}`} />
                  {link.name}
                </Link>
              );
            })}
          </nav>
        </div>

        {/* User Status & Sign Out */}
        <div className="flex items-center gap-3">
          <Link
            to="/profile"
            className="flex items-center gap-2.5 p-1.5 rounded-lg hover:bg-slate-100 transition"
          >
            <div className="w-8 h-8 rounded-full bg-indigo-100 text-indigo-700 border border-indigo-200 overflow-hidden flex items-center justify-center text-xs font-bold">
              {currentUser?.avatar_url ? (
                <img
                  src={`http://localhost:8000${currentUser.avatar_url}`}
                  alt="Avatar"
                  className="w-full h-full object-cover"
                />
              ) : (
                currentUser?.name?.charAt(0).toUpperCase() || "U"
              )}
            </div>
            <span className="hidden sm:inline text-sm font-medium text-slate-700">
              {currentUser?.name || "User"}
            </span>
          </Link>

          <button
            onClick={handleLogout}
            className="p-2 text-slate-400 hover:text-rose-600 hover:bg-rose-50 rounded-lg transition"
            title="Sign Out"
          >
            <LogOut className="w-5 h-5" />
          </button>
        </div>
      </div>
    </header>
  );
}