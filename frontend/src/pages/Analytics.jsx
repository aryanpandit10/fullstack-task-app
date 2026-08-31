import React, { useEffect, useState } from "react";
import { Layers, CheckCircle2, Clock, BarChart3, ArrowUpRight } from "lucide-react";
import API from "../services/api";
import Navbar from "../components/Navbar";

export default function Analytics() {
  const [currentUser, setCurrentUser] = useState(null);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUserData();
    fetchStats();
  }, []);

  const fetchUserData = async () => {
    try {
      const res = await API.get("/users/me");
      setCurrentUser(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchStats = async () => {
    try {
      const res = await API.get("/items/analytics/stats");
      setStats(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800 flex flex-col">
      <Navbar currentUser={currentUser} />

      <main className="max-w-7xl mx-auto px-4 sm:px-6 py-8 flex-1 w-full space-y-8">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Performance Analytics</h1>
          <p className="text-slate-500 text-sm">Visual summary of your tasks, progress, and velocity.</p>
        </div>

        {/* Metrics Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs space-y-2">
            <div className="flex items-center justify-between text-indigo-600">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-500">Total Tasks</span>
              <Layers className="w-5 h-5" />
            </div>
            <div className="text-3xl font-extrabold text-slate-900">{stats?.total ?? 0}</div>
            <p className="text-xs text-slate-400">All registered items</p>
          </div>

          <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs space-y-2">
            <div className="flex items-center justify-between text-emerald-600">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-500">Completed</span>
              <CheckCircle2 className="w-5 h-5" />
            </div>
            <div className="text-3xl font-extrabold text-slate-900">{stats?.completed ?? 0}</div>
            <p className="text-xs text-emerald-600 font-medium">Finished workflows</p>
          </div>

          <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs space-y-2">
            <div className="flex items-center justify-between text-amber-600">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-500">In Progress</span>
              <Clock className="w-5 h-5" />
            </div>
            <div className="text-3xl font-extrabold text-slate-900">{stats?.in_progress ?? 0}</div>
            <p className="text-xs text-amber-600 font-medium">Currently active</p>
          </div>

          <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs space-y-2">
            <div className="flex items-center justify-between text-purple-600">
              <span className="text-xs font-semibold uppercase tracking-wider text-slate-500">Completion Rate</span>
              <BarChart3 className="w-5 h-5" />
            </div>
            <div className="text-3xl font-extrabold text-slate-900">{stats?.completion_rate ?? 0}%</div>
            <p className="text-xs text-purple-600 font-medium">Overall efficiency</p>
          </div>
        </div>

        {/* Priority Breakdown Card */}
        <div className="bg-white border border-slate-200/90 rounded-2xl p-6 shadow-xs space-y-6">
          <h2 className="text-base font-bold text-slate-900">Task Priority Distribution</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-4 rounded-xl bg-rose-50 border border-rose-100 flex items-center justify-between">
              <div>
                <p className="text-xs font-semibold text-rose-700 uppercase">High Priority</p>
                <p className="text-2xl font-bold text-rose-900 mt-1">{stats?.priority_breakdown?.high ?? 0}</p>
              </div>
              <ArrowUpRight className="w-6 h-6 text-rose-400" />
            </div>

            <div className="p-4 rounded-xl bg-amber-50 border border-amber-100 flex items-center justify-between">
              <div>
                <p className="text-xs font-semibold text-amber-700 uppercase">Medium Priority</p>
                <p className="text-2xl font-bold text-amber-900 mt-1">{stats?.priority_breakdown?.medium ?? 0}</p>
              </div>
              <ArrowUpRight className="w-6 h-6 text-amber-400" />
            </div>

            <div className="p-4 rounded-xl bg-emerald-50 border border-emerald-100 flex items-center justify-between">
              <div>
                <p className="text-xs font-semibold text-emerald-700 uppercase">Low Priority</p>
                <p className="text-2xl font-bold text-emerald-900 mt-1">{stats?.priority_breakdown?.low ?? 0}</p>
              </div>
              <ArrowUpRight className="w-6 h-6 text-emerald-400" />
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}