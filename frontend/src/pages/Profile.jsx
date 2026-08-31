import React, { useEffect, useState } from "react";
import { Camera, User, Mail, ShieldCheck, Check } from "lucide-react";
import API from "../services/api";
import Navbar from "../components/Navbar";

export default function Profile() {
  const [currentUser, setCurrentUser] = useState(null);
  const [name, setName] = useState("");
  const [savedMessage, setSavedMessage] = useState(false);

  useEffect(() => {
    fetchUserData();
  }, []);

  const fetchUserData = async () => {
    try {
      const res = await API.get("/users/me");
      setCurrentUser(res.data);
      setName(res.data.name);
    } catch (err) {
      console.error(err);
    }
  };

  const handleAvatarUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await API.post("/users/me/avatar", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setCurrentUser((prev) => ({ ...prev, avatar_url: res.data.avatar_url }));
    } catch (err) {
      alert("Failed to upload avatar image.");
    }
  };

  const handleSaveProfile = async (e) => {
    e.preventDefault();
    try {
      const res = await API.put("/users/me", { name });
      setCurrentUser(res.data);
      setSavedMessage(true);
      setTimeout(() => setSavedMessage(false), 3000);
    } catch (err) {
      alert("Failed to update profile name.");
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800 flex flex-col">
      <Navbar currentUser={currentUser} />

      <main className="max-w-4xl mx-auto px-4 sm:px-6 py-10 flex-1 w-full space-y-8">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Account Profile</h1>
          <p className="text-slate-500 text-sm">Manage your personal details and account preferences.</p>
        </div>

        <div className="bg-white border border-slate-200/90 rounded-2xl p-8 shadow-xs space-y-8">
          {/* Avatar Section */}
          <div className="flex flex-col sm:flex-row items-center gap-6 pb-6 border-b border-slate-100">
            <div className="relative group">
              <div className="w-24 h-24 rounded-full border-2 border-indigo-100 bg-indigo-50 overflow-hidden flex items-center justify-center text-2xl font-bold text-indigo-700">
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
              <label className="absolute inset-0 rounded-full bg-slate-900/50 flex items-center justify-center opacity-0 group-hover:opacity-100 cursor-pointer transition text-white">
                <Camera className="w-6 h-6" />
                <input type="file" className="hidden" accept="image/*" onChange={handleAvatarUpload} />
              </label>
            </div>
            <div className="text-center sm:text-left space-y-1">
              <h3 className="font-semibold text-slate-900 text-lg">{currentUser?.name}</h3>
              <p className="text-xs text-slate-500">Click the avatar picture above to upload a new profile photo.</p>
            </div>
          </div>

          {/* Profile Form */}
          <form onSubmit={handleSaveProfile} className="space-y-5">
            <div>
              <label className="block text-xs font-semibold text-slate-600 mb-1.5 flex items-center gap-1.5">
                <User className="w-4 h-4 text-slate-400" /> Full Name
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="w-full bg-slate-50 border border-slate-200 px-4 py-2.5 rounded-xl text-sm text-slate-900 focus:outline-none focus:border-indigo-500 focus:bg-white"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-600 mb-1.5 flex items-center gap-1.5">
                <Mail className="w-4 h-4 text-slate-400" /> Email Address
              </label>
              <input
                type="email"
                disabled
                value={currentUser?.email || ""}
                className="w-full bg-slate-100 border border-slate-200 px-4 py-2.5 rounded-xl text-sm text-slate-500 cursor-not-allowed"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-600 mb-1.5 flex items-center gap-1.5">
                <ShieldCheck className="w-4 h-4 text-slate-400" /> Access Role
              </label>
              <span className="inline-block px-3 py-1 bg-indigo-50 text-indigo-700 rounded-lg text-xs font-semibold capitalize border border-indigo-100">
                {currentUser?.role || "User"}
              </span>
            </div>

            <div className="flex items-center gap-4 pt-4 border-t border-slate-100">
              <button
                type="submit"
                className="bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-2.5 rounded-xl text-sm font-medium shadow-sm transition"
              >
                Save Changes
              </button>
              {savedMessage && (
                <span className="text-xs font-medium text-emerald-600 flex items-center gap-1">
                  <Check className="w-4 h-4" /> Profile updated successfully!
                </span>
              )}
            </div>
          </form>
        </div>
      </main>
    </div>
  );
}