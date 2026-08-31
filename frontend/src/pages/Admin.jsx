import React, { useEffect, useState } from "react";
import API from "../services/api";
import Navbar from "../components/Navbar";
import AdminPanel from "../components/AdminPanel";

export default function Admin() {
  const [currentUser, setCurrentUser] = useState(null);

  useEffect(() => {
    fetchUserData();
  }, []);

  const fetchUserData = async () => {
    try {
      const res = await API.get("/users/me");
      setCurrentUser(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800 flex flex-col">
      <Navbar currentUser={currentUser} />

      <main className="max-w-7xl mx-auto px-4 sm:px-6 py-8 flex-1 w-full space-y-6">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">System Administration</h1>
          <p className="text-slate-500 text-sm">Manage registered system accounts and permissions.</p>
        </div>

        <AdminPanel currentUser={currentUser} />
      </main>
    </div>
  );
}