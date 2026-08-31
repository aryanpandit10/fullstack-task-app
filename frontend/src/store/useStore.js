import { create } from "zustand";
import API from "../services/api";

export const useStore = create((set, get) => ({
  user: null,
  isAuthenticated: !!(localStorage.getItem("access_token") || sessionStorage.getItem("access_token")),
  notifications: [],

  // Set user data
  setUser: (user) => set({ user, isAuthenticated: !!user }),

  // Fetch current user from token
  fetchCurrentUser: async () => {
    try {
      const res = await API.get("/users/me");
      set({ user: res.data, isAuthenticated: true });
      return res.data;
    } catch (err) {
      get().logout();
    }
  },

  // Logout action
  logout: () => {
    localStorage.removeItem("access_token");
    sessionStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    sessionStorage.removeItem("refresh_token");
    set({ user: null, isAuthenticated: false });
  },

  // Toast / Notification system
  addNotification: (message, type = "info") => {
    const id = Date.now();
    set((state) => ({
      notifications: [...state.notifications, { id, message, type }],
    }));
    setTimeout(() => {
      set((state) => ({
        notifications: state.notifications.filter((n) => n.id !== id),
      }));
    }, 4000);
  },

  removeNotification: (id) =>
    set((state) => ({
      notifications: state.notifications.filter((n) => n.id !== id),
    })),
}));