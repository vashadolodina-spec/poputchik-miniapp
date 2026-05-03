import { create } from "zustand";

type TrackingPoint = { user_id: number; lat: number; lon: number; last_update: string };

type TrackingState = {
  points: TrackingPoint[];
  setPoints: (points: TrackingPoint[]) => void;
};

export const useTrackingStore = create<TrackingState>((set) => ({
  points: [],
  setPoints: (points) => set({ points })
}));
