import { create } from "zustand";

type RouteState = {
  generated: any | null;
  active: any | null;
  setGenerated: (data: any) => void;
  setActive: (data: any) => void;
};

export const useRouteStore = create<RouteState>((set) => ({
  generated: null,
  active: null,
  setGenerated: (data) => set({ generated: data }),
  setActive: (data) => set({ active: data })
}));
