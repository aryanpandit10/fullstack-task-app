import React from "react";
import { useStore } from "../store/useStore";
import { CheckCircle2, AlertCircle, Info, X } from "lucide-react";

export default function ToastContainer() {
  const { notifications, removeNotification } = useStore();

  if (notifications.length === 0) return null;

  return (
    <div className="fixed bottom-4 right-4 z-50 flex flex-col gap-2 max-w-sm w-full pointer-events-none">
      {notifications.map((n) => (
        <div
          key={n.id}
          className={`pointer-events-auto p-4 rounded-xl border flex items-center justify-between shadow-2xl transition-all duration-300 ${
            n.type === "success"
              ? "bg-emerald-950/90 border-emerald-500/40 text-emerald-200"
              : n.type === "error"
              ? "bg-red-950/90 border-red-500/40 text-red-200"
              : "bg-slate-900/90 border-slate-700 text-slate-200"
          }`}
        >
          <div className="flex items-center gap-2.5 text-xs font-medium">
            {n.type === "success" && <CheckCircle2 className="w-4 h-4 text-emerald-400 flex-shrink-0" />}
            {n.type === "error" && <AlertCircle className="w-4 h-4 text-red-400 flex-shrink-0" />}
            {n.type === "info" && <Info className="w-4 h-4 text-blue-400 flex-shrink-0" />}
            <span>{n.message}</span>
          </div>
          <button
            onClick={() => removeNotification(n.id)}
            className="text-slate-400 hover:text-white ml-3"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        </div>
      ))}
    </div>
  );
}